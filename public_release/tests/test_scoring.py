from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("score_study", ROOT / "src" / "score_study.py")
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)

def test_numeric_tolerance():
    assert scorer.equal_parsed(1.0004, "1.000", "number")
    assert not scorer.equal_parsed(1.0006, "1.000", "number")

def test_complex_pair_tolerance():
    assert scorer.equal_parsed((1.0004, -2.0004), "1.000,-2.000", "complex_pair")
    assert not scorer.equal_parsed((1.0000, -2.0006), "1.000,-2.000", "complex_pair")

def test_label_normalization():
    assert scorer.parse_answer("Uniform Low", "label") == "uniform_low"
    assert scorer.parse_answer("other-rate-pattern", "label") == "other_rate_pattern"

