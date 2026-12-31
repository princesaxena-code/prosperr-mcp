"""The working shown for a line must add up to the engine's figure, for thousands of invented people."""
import random

import pytest

from app.results.explain import explain
from prosperr.engine import compute_itr1, compute_itr2, compute_itr3, compute_itr4
from tests.invented import itr1_taxpayer
from tests.invented_business import itr3_taxpayer, itr4_taxpayer, with_units
from tests.invented_gains import with_gains

ONLY_IN_WORDS = {"interest_234A", "interest_234B", "interest_234C"}  # when part payments or dated income change them month by month


@pytest.mark.parametrize("form, make, compute", [
    ("ITR-1", itr1_taxpayer, compute_itr1), ("ITR-2", with_gains, compute_itr2), ("ITR-2", lambda rng: with_gains(rng, resident=False), compute_itr2),
    ("ITR-3", itr3_taxpayer, compute_itr3), ("ITR-3", with_units, compute_itr3), ("ITR-4", itr4_taxpayer, compute_itr4), ("ITR-4", lambda rng: itr4_taxpayer(rng, "firm"), compute_itr4)])
@pytest.mark.parametrize("seed", range(3))
def test_every_working_adds_up(form, make, compute, seed):
    rng, seen = random.Random(f"explain {seed}"), 0
    for _ in range(200):
        t = make(rng)
        result = compute(t)
        for regime in ("new_regime", "old_regime"):
            for line in explain(form, t.model_dump(mode="json", exclude_unset=True), result.get(regime, {})):
                seen += 1
                assert line["rule"], line
                if line["steps"]:
                    assert line["adds_up"], (line, t)
                else:
                    assert not line["value"] or line["line"] in ONLY_IN_WORDS and line["text"], line
    assert seen > 2000
