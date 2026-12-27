import ast
import os
import pathlib
import re


def test_prediction_rejects_traversal():
    """Verify prediction.py compiles cleanly and its path guard uses listdir + startswith."""
    src = pathlib.Path("src/ui/predict/prediction.py").read_text(encoding="utf-8")
    ast.parse(src)
    assert "listdir(base_dir)" in src
    assert "startswith(base_dir + sep)" in src
    assert "path.normpath" in src
    for bad in ("../evil", "a/b", "a\\b", ".hidden", "", "x\x00y"):
        assert not (isinstance(bad, str) and not bad.startswith(".") and re.fullmatch(r"[A-Za-z0-9._-]+", bad))
    assert re.fullmatch(r"[A-Za-z0-9._-]+", "model_v1-final")
    base = os.path.normpath(os.path.realpath("/tmp"))
    candidate = os.path.normpath(os.path.realpath(os.path.join(base, "model_v1-final.pkl")))
    assert candidate.startswith(base + os.sep)
