"""Interest and the late fee against the formulas of the department's offline utility (v1.2.5), on invented taxpayers."""
import os
import random
import shutil

import pytest

from prosperr.engine import compute_itr1, compute_itr2
from tests.helpers import tp, tp2
from tests.official_utility import offline

pytestmark = [pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the utility's formulas"), pytest.mark.usefixtures("portal")]
ROUNDS = int(os.environ.get("ROUNDS", 300))
SOLD_ON = ("2025-05-20", "2025-08-20", "2025-11-20", "2026-02-20", "2026-03-25")
ADVANCE = ("2025-06-10", "2025-06-16", "2025-06-17", "2025-09-15", "2025-09-18", "2025-09-20", "2025-09-21", "2025-12-15", "2025-12-16",
           "2026-03-10", "2026-03-16", "2026-03-17", "2026-03-31")
LATER = ("2026-04-20", "2026-06-10", "2026-07-20", "2026-08-15", "2026-11-05")


def taxpayer(rng, form: str, dated: bool):
    """(taxpayer, result in one regime, 20% gains by period, 12.5% gains by period), or None if the income is too high for the form."""
    regime = rng.choice(["new", "old"])
    make, compute = (tp, compute_itr1) if form == "itr1" else (tp2, compute_itr2)
    other = {"other": rng.randrange(600000, 3700000 if form == "itr1" else 9000000, 1000)}
    dividend, short_term, long_term, sales = [0] * 5, [0] * 5, [0] * 5, []
    if dated and (form == "itr1" or rng.random() < 0.5):
        dividend[rng.randrange(5)] += rng.randrange(50000, 600000, 1000)
        dividend[rng.randrange(5)] += rng.randrange(50000, 600000, 1000)
        other |= {"dividend": sum(dividend), "dividend_by_period": dividend}
    for _ in range(rng.choice([1, 2]) if dated and form == "itr2" else 0):
        i, gain, short = rng.randrange(5), rng.randrange(100000, 3000000, 1000), rng.random() < 0.5
        (short_term if short else long_term)[i] += gain
        sales.append(dict(kind="listed_equity" if short else "other_asset", bought_on="2025-04-10" if short else "2020-04-10",
                          sold_on=SOLD_ON[i], sale_price=gain, cost=0))
    facts = dict(date_of_birth=rng.choice(["1990-06-15"] * 6 + ["1960-05-05", "1940-05-05"]), salaries=[], other_sources=other,
                 filing_date=rng.choice(["2026-06-20", "2026-07-28", "2026-07-31", "2026-09-10", "2026-12-28"])) | ({"sales": sales} if sales else {})
    first = compute(make(**facts))[f"{regime}_regime"]
    if "net_tax" not in first:
        return None
    tds = int(first["net_tax"] * rng.choice([0, 0, 0.2, 0.5, 0.9]))

    def paid(days, shares, most):
        chosen = [d for d in rng.sample(days, rng.randrange(most)) if d <= facts["filing_date"]]
        return [dict(paid_on=d, amount=a) for d in chosen if (a := int((first["net_tax"] - tds) * rng.choice(shares)))]
    t = make(**facts, tds_tcs=tds, advance_tax=paid(ADVANCE, [0.05, 0.12, 0.13, 0.15, 0.31, 0.36, 0.45, 0.6], 5), self_assessment_tax=paid(LATER, [0.1, 0.3, 0.7], 3))
    return t, compute(t)[f"{regime}_regime"], short_term, long_term


def compared(form: str, dated: bool) -> list:
    rng = random.Random(f"{form} {dated}")
    people = [x for x in (taxpayer(rng, form, dated) for _ in range(ROUNDS)) if x]
    cases = [offline.itr1(t, r) if form == "itr1" else offline.itr2(t, r, short, long) for t, r, short, long in people]
    return [(t, r, u) for (t, r, _, _), u in zip(people, offline.interest(cases))]


@pytest.mark.parametrize("dated", [False, True])
@pytest.mark.parametrize("form", ["itr1", "itr2"])
def test_interest_and_fee_match(form, dated):
    # ITR-1 charges on the exact shortfall, not on full hundreds as Rule 119A says: up to Rs 1 a month on each of four instalments.
    near = 12 if form == "itr1" else 4
    for t, r, utility in compared(form, dated):
        due = r["net_tax"] - t.tds_tcs
        for line in ("234C", "234B", "234A", "234F"):
            if line == "234A" and 0 < due and (due < 10000 or r["advance_tax"] * 10 >= due * 9) and t.self_assessment_tax:
                continue  # the utility sets a payment off against 234B interest even when none is charged
            ours = r[("fee_" if line == "234F" else "interest_") + line]
            assert abs(ours - utility[line]) <= near, (line, ours, utility, t.model_dump_json(exclude_defaults=True))
