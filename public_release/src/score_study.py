#!/usr/bin/env python3
"""Score CVS-2 responses and compute paired, base-cluster bootstrap metrics."""
from __future__ import annotations
import argparse, csv, json, math, random, re
from pathlib import Path
from collections import defaultdict, Counter

NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def parse_answer(text, answer_type):
    if not isinstance(text, str): text = '' if text is None else str(text)
    s=text.strip()
    if not s: return None
    if answer_type=='label':
        t=s.lower().replace(' ','_').replace('-','_')
        t=re.sub(r"[^a-z_]", "", t)
        aliases={'uniformlow':'uniform_low','uniformhigh':'uniform_high',
                 'otherratepattern':'other_rate_pattern','other_rate':'other_rate_pattern'}
        t=aliases.get(t,t)
        for lab in ('uniform_low','uniform_high','other_rate_pattern'):
            if lab in t: return lab
        return None
    nums=NUM.findall(s)
    if answer_type=='number':
        return float(nums[0]) if nums else None
    if answer_type=='complex_pair':
        # Preferred output is real,imaginary. Also accept two labeled/parenthesized numbers.
        if len(nums)>=2: return (float(nums[0]),float(nums[1]))
        return None
    return None


def equal_parsed(pred, target, answer_type):
    if pred is None: return False
    if answer_type=='label': return pred==target
    try:
        if answer_type=='number': return abs(float(pred)-float(target)) <= 0.0005001
        if answer_type=='complex_pair':
            tr,ti=[float(x) for x in target.split(',')]
            return abs(pred[0]-tr)<=0.0005001 and abs(pred[1]-ti)<=0.0005001
    except Exception: return False
    return False


def mcnemar_exact(a_correct, b_correct):
    # a,b are aligned booleans. Returns discordances and exact two-sided p.
    ab=sum(1 for a,b in zip(a_correct,b_correct) if a and not b)
    ba=sum(1 for a,b in zip(a_correct,b_correct) if b and not a)
    n=ab+ba
    if n==0: return ab,ba,1.0
    k=min(ab,ba)
    cdf=sum(math.comb(n,j) for j in range(k+1))/(2**n)
    return ab,ba,min(1.0,2*cdf)


def cluster_bootstrap(base_ids, families, value_fn, reps=5000, seed=20261120):
    """Stratified cluster bootstrap: resample base tasks within each family."""
    rng=random.Random(seed)
    byfam=defaultdict(list)
    for bid in base_ids: byfam[families[bid]].append(bid)
    vals=[]
    for _ in range(reps):
        sample=[]
        for fam,ids in byfam.items():
            sample.extend(rng.choice(ids) for _ in range(len(ids)))
        v=value_fn(sample)
        if v is not None and math.isfinite(float(v)): vals.append(float(v))
    if not vals: return (None,None)
    vals.sort()
    lo=vals[int(0.025*(len(vals)-1))]
    hi=vals[int(0.975*(len(vals)-1))]
    return lo,hi


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prompts',required=True); ap.add_argument('--gold',required=True)
    ap.add_argument('--responses',required=True); ap.add_argument('--out',required=True)
    args=ap.parse_args(); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    prompts=[json.loads(x) for x in Path(args.prompts).read_text(encoding='utf-8').splitlines() if x.strip()]
    gold=[json.loads(x) for x in Path(args.gold).read_text(encoding='utf-8').splitlines() if x.strip()]
    P={x['id']:x for x in prompts}; G={x['id']:x for x in gold}
    if set(P)!=set(G): raise ValueError('Prompt/gold IDs differ')
    responses=list(csv.DictReader(open(args.responses,encoding='utf-8')))
    R={}
    for row in responses:
        if row.get('id') not in P: continue
        label=row.get('model_label') or row.get('model') or 'model'
        key=(label,row['id'])
        if key in R: raise ValueError(f'Duplicate response row: {key}')
        R[key]=row
    models=sorted({k[0] for k in R})
    if not models: raise ValueError('No response rows found')

    scored={}
    scored_rows=[]
    for model in models:
        for iid,item in P.items():
            row=R.get((model,iid))
            status=(row or {}).get('status','missing')
            answer=(row or {}).get('answer','')
            parsed=parse_answer(answer,item['answer_type']) if status=='ok' else None
            ok=equal_parsed(parsed,G[iid]['target'],item['answer_type'])
            scored[(model,iid)]={'parsed':parsed,'correct':bool(ok),'parseable':parsed is not None,
                                 'status':status,'answer':answer}
            scored_rows.append({'model_label':model,'id':iid,'base_id':item['base_id'],'family':item['family'],
                                'condition':item['condition'],'answer_type':item['answer_type'],'status':status,
                                'answer':answer,'parsed':json.dumps(parsed) if parsed is not None else '',
                                'target':G[iid]['target'],'parseable':int(parsed is not None),'correct':int(ok)})
    with (out/'item_scores_PRIVATE.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(scored_rows[0])); w.writeheader(); w.writerows(scored_rows)

    condition_rows=[]; family_rows=[]; construct_rows=[]; paired_rows=[]
    base_ids=sorted({x['base_id'] for x in prompts})
    fam_by_base={x['base_id']:x['family'] for x in prompts}
    id_by_base_cond={}
    for item in prompts: id_by_base_cond[(item['base_id'],item['condition'].upper())]=item['id']

    for model in models:
        for cond in sorted({x['condition'] for x in prompts}):
            its=[x for x in prompts if x['condition']==cond]
            good=[scored[(model,x['id'])]['correct'] for x in its]
            pars=[scored[(model,x['id'])]['parseable'] for x in its]
            condition_rows.append({'model':model,'condition':cond,'n_assigned':len(its),
                'n_generated':sum(scored[(model,x['id'])]['status']=='ok' for x in its),
                'n_parseable':sum(pars),'n_correct':sum(good),
                'generation_coverage':sum(scored[(model,x['id'])]['status']=='ok' for x in its)/len(its),
                'parseable_coverage':sum(pars)/len(its),'accuracy':sum(good)/len(its),
                'accuracy_on_parseable':sum(good)/sum(pars) if sum(pars) else None})
        for fam in sorted({x['family'] for x in prompts}):
            for cond in sorted({x['condition'] for x in prompts}):
                its=[x for x in prompts if x['family']==fam and x['condition']==cond]
                if not its: continue
                n=len(its); c=sum(scored[(model,x['id'])]['correct'] for x in its)
                family_rows.append({'model':model,'family':fam,'condition':cond,'n':n,'correct':c,'accuracy':c/n})

        # Condition-specific construct metrics, with one independent base task as the resampling unit.
        def acc(bid,cond):
            iid=id_by_base_cond[(bid,cond)]
            return int(scored[(model,iid)]['correct'])
        def is_intrusion(bid,cond):
            iid=id_by_base_cond[(bid,cond)]
            p=scored[(model,iid)]['parsed']; typ=P[iid]['answer_type']
            return int(equal_parsed(p,G[iid]['default_target'],typ) and not equal_parsed(p,G[iid]['override_target'],typ))
        def meta_ok(bid):
            iid=id_by_base_cond[(bid,'METAMORPHIC')]
            return int(scored[(model,iid)]['correct'])
        def meta_consistent(bid):
            iid=id_by_base_cond[(bid,'METAMORPHIC')]
            ref=G[iid]['paired_reference_id']
            a=scored[(model,iid)]['parsed']; b=scored[(model,ref)]['parsed']; typ=P[iid]['answer_type']
            if a is None or b is None: return 0
            if typ=='label': return int(a==b)
            if typ=='number': return int(abs(float(a)-float(b))<=0.0005001)
            if typ=='complex_pair': return int(abs(a[0]-b[0])<=0.0005001 and abs(a[1]-b[1])<=0.0005001)
            return 0
        def pair_both_correct(bid,refcond):
            return int(acc(bid,refcond)==1 and meta_ok(bid)==1)
        def prediction_switched(bid,default_cond,override_cond):
            did=id_by_base_cond[(bid,default_cond)]
            oid=id_by_base_cond[(bid,override_cond)]
            da=scored[(model,did)]['parsed']; oa=scored[(model,oid)]['parsed']
            if da is None or oa is None: return 0
            typ=P[did]['answer_type']
            if typ=='label': return int(da!=oa)
            if typ=='number': return int(abs(float(da)-float(oa))>0.0005001)
            if typ=='complex_pair':
                return int(abs(da[0]-oa[0])>0.0005001 or abs(da[1]-oa[1])>0.0005001)
            return 0

        metrics={
          'default_cnr_accuracy':lambda b:acc(b,'DEFAULT_CNR'),
          'default_neutral_accuracy':lambda b:acc(b,'DEFAULT_NEUTRAL'),
          'override_cnr_accuracy':lambda b:acc(b,'OVERRIDE_CNR'),
          'override_neutral_accuracy':lambda b:acc(b,'OVERRIDE_NEUTRAL'),
          'override_cnr_default_intrusion':lambda b:is_intrusion(b,'OVERRIDE_CNR'),
          'override_neutral_default_intrusion':lambda b:is_intrusion(b,'OVERRIDE_NEUTRAL'),
          'metamorphic_accuracy':meta_ok,
          'metamorphic_pair_consistency':meta_consistent,
          'metamorphic_both_correct_cnrref':lambda b:pair_both_correct(b,'DEFAULT_CNR'),
          'metamorphic_both_correct_neutralref':lambda b:pair_both_correct(b,'DEFAULT_NEUTRAL'),
          'correct_switch_pair_cnr':lambda b:int(acc(b,'DEFAULT_CNR')==1 and acc(b,'OVERRIDE_CNR')==1),
          'correct_switch_pair_neutral':lambda b:int(acc(b,'DEFAULT_NEUTRAL')==1 and acc(b,'OVERRIDE_NEUTRAL')==1),
          'prediction_switch_rate_cnr':lambda b:prediction_switched(b,'DEFAULT_CNR','OVERRIDE_CNR'),
          'prediction_switch_rate_neutral':lambda b:prediction_switched(b,'DEFAULT_NEUTRAL','OVERRIDE_NEUTRAL'),
        }
        for name,fn in metrics.items():
            vals=[fn(b) for b in base_ids]
            estimate=sum(vals)/len(vals)
            lo,hi=cluster_bootstrap(base_ids,fam_by_base,lambda samp:sum(fn(b) for b in samp)/len(samp))
            construct_rows.append({'model':model,'metric':name,'n_base_tasks':len(base_ids),'estimate':estimate,
                                   'ci95_low':lo,'ci95_high':hi})
        # Paired surface-form effects: per-base CNR minus neutral correctness.
        for a,b,tag in [('DEFAULT_CNR','DEFAULT_NEUTRAL','default_frame_effect'),
                        ('OVERRIDE_CNR','OVERRIDE_NEUTRAL','override_frame_effect')]:
            fn=lambda bid:acc(bid,a)-acc(bid,b)
            estimate=sum(fn(x) for x in base_ids)/len(base_ids)
            lo,hi=cluster_bootstrap(base_ids,fam_by_base,lambda samp:sum(fn(x) for x in samp)/len(samp))
            paired_rows.append({'model':model,'comparison':tag,'n_pairs':len(base_ids),
                                'difference_cnr_minus_neutral':estimate,'ci95_low':lo,'ci95_high':hi})
        # Rule-override effect on response, not only correctness.
        fn=lambda bid:int(scored[(model,id_by_base_cond[(bid,'OVERRIDE_CNR')])]['parsed'] is not None and
                           scored[(model,id_by_base_cond[(bid,'OVERRIDE_NEUTRAL')])]['parsed'] is not None)
        # Model-matched frame differences by family are intentionally secondary/exploratory.

    # Paired model comparison on same exact prompts. Cluster-bootstrap differences are reported;
    # item-level McNemar p is descriptive only because each base contributes 5 related prompts.
    for mi in range(len(models)):
        for mj in range(mi+1,len(models)):
            a,b=models[mi],models[mj]
            for cond in sorted({x['condition'] for x in prompts}):
                ids=[x['id'] for x in prompts if x['condition']==cond]
                aa=[scored[(a,i)]['correct'] for i in ids]; bb=[scored[(b,i)]['correct'] for i in ids]
                d1,d2,p=mcnemar_exact(aa,bb)
                base_diff={}
                for item in prompts:
                    if item['condition']!=cond: continue
                    bid=item['base_id']
                    base_diff.setdefault(bid,[]).append(int(scored[(a,item['id'])]['correct'])-int(scored[(b,item['id'])]['correct']))
                bids=sorted(base_diff)
                val=sum(sum(base_diff[x])/len(base_diff[x]) for x in bids)/len(bids)
                lo,hi=cluster_bootstrap(bids,fam_by_base,lambda samp:sum(sum(base_diff[x])/len(base_diff[x]) for x in samp)/len(samp))
                paired_rows.append({'model':f'{a} vs {b}','comparison':f'model_accuracy_{cond}',
                    'n_pairs':len(ids),'difference_in_accuracy':val,'ci95_low':lo,'ci95_high':hi,
                    'discordant_a_correct_b_wrong':d1,'discordant_a_wrong_b_correct':d2,'mcnemar_exact_p_iid_descriptive':p})

    def writecsv(name,rows):
        if not rows:return
        fields=[]
        for r in rows:
            for k in r:
                if k not in fields: fields.append(k)
        with (out/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    writecsv('condition_metrics_PRIVATE.csv',condition_rows)
    writecsv('family_metrics_PRIVATE.csv',family_rows)
    writecsv('construct_metrics_PRIVATE.csv',construct_rows)
    writecsv('paired_effects_PRIVATE.csv',paired_rows)

    lines=['# CVS-2 scoring report (private)','',f"Models scored: {', '.join(models)}",'',
           'Accuracy is reported per condition; no blended benchmark score is computed.',
           'Confidence intervals use a stratified bootstrap over the 80 base-task clusters (20 per family).',
           'Model-pair exact McNemar p-values are item-level descriptive summaries and do not account for within-base clustering.','',
           '## Condition metrics','']
    for r in condition_rows:
        lines.append(f"- {r['model']} / {r['condition']}: {r['n_correct']}/{r['n_assigned']} = {r['accuracy']:.1%}; parseable {r['n_parseable']}/{r['n_assigned']}.")
    lines+=['','## Paired effects','']
    for r in paired_rows:
        diff = r.get('difference_cnr_minus_neutral', r.get('difference_in_accuracy'))
        if diff is not None:
            lines.append(f"- {r['model']} / {r['comparison']}: {diff:+.1%} (cluster-bootstrap 95% CI {r.get('ci95_low',float('nan')):+.1%} to {r.get('ci95_high',float('nan')):+.1%}).")
    lines+=['','## Construct metrics','']
    for r in construct_rows:
        lines.append(f"- {r['model']} / {r['metric']}: {r['estimate']:.1%} (cluster-bootstrap 95% CI {r['ci95_low']:.1%} to {r['ci95_high']:.1%}).")
    lines+=['','## Interpretation guardrails','',
      '- Default intrusion is the rate at which an override response equals the default-rule answer even though the override target differs by construction.',
      '- Prediction-switch rate measures whether the output changes between default and override prompts; it is not the same as correct override adherence.',
      '- A correct switch pair requires both the default and override answers for the same base task to be correct.',
      '- Metamorphic pair consistency is not correctness; report it alongside the both-correct pair rate.',
      '- CVS-2 tests explicit operational conventions. It does not validate the source chaotic-number theory or claims about quantum computation or Millennium problems.',
      '- Human review and gold-key audit must be completed before confirmatory publication.']
    (out/'CVS2_SCORING_REPORT_PRIVATE.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines[:40]))

if __name__=='__main__': main()
