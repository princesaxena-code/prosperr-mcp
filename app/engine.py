"""The app's only door to the tax engine."""
import subprocess

from prosperr.common import RULES
from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer

from .config import ROOT

MODELS = {"ITR-1": Taxpayer, "ITR-2": Itr2Taxpayer}
_COMPUTE = {"ITR-1": compute_itr1, "ITR-2": compute_itr2}


def compute(form: str, inputs: dict) -> dict:
    return _COMPUTE[form](MODELS[form](**inputs))


def version() -> str:
    """The engine's commit, with + if it has changes that are not committed."""
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=False).stdout.strip()
    return (git("rev-parse", "--short", "HEAD") or "unknown") + ("+" if git("status", "--porcelain", "prosperr") else "")


__all__ = ["MODELS", "RULES", "compute", "version"]
