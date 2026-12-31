"""The app's only door to the tax engine."""
import subprocess

from prosperr.common import RULES
from prosperr.engine import compute_itr1, compute_itr2, compute_itr3, compute_itr4
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.itr4_models import Itr4Taxpayer
from prosperr.models import Taxpayer
from prosperr.sections import cite, in_words_of_the_act
from prosperr.years import FILES, FIRST, current_year, in_year

from .config import ROOT

MODELS = {"ITR-1": Taxpayer, "ITR-2": Itr2Taxpayer, "ITR-3": Itr3Taxpayer, "ITR-4": Itr4Taxpayer}
YEARS = tuple(FILES)
_COMPUTE = {"ITR-1": compute_itr1, "ITR-2": compute_itr2, "ITR-3": compute_itr3, "ITR-4": compute_itr4}


def compute(form: str, inputs: dict) -> dict:
    return _COMPUTE[form](MODELS[form](**inputs))


def version() -> str:
    """The engine's commit, with + if it has changes that are not committed."""
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=False).stdout.strip()
    return (git("rev-parse", "--short", "HEAD") or "unknown") + ("+" if git("status", "--porcelain", "prosperr") else "")


def schema(form: str) -> dict:
    """What the form's input looks like, in the words of the current year's Act."""
    return in_words_of_the_act(MODELS[form].model_json_schema())


__all__ = ["FIRST", "MODELS", "RULES", "YEARS", "cite", "compute", "current_year", "in_words_of_the_act", "in_year", "schema", "version"]
