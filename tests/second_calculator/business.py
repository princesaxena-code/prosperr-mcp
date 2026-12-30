"""ITR-3 of a resident aged 30 with businesses, losses and earlier losses, worked out a second time. Nothing here is taken from the engine. The tax itself
comes from the second calculator for ITR-2, whose slabs and rates hold for both years."""
from fractions import Fraction as F
from itertools import permutations

from tests.second_calculator.itr2 import NOTHING, compute

RATES = (15, 30, 40, 45)


def person(rng) -> dict:
    def some(limit, chance=0.5):
        return rng.randrange(0, limit, 1000) if rng.random() < chance else 0

    def business(kind) -> dict:
        return dict(kind=kind, profit=rng.randrange(-1500000, 2500000, 1000) if kind != "speculation" else rng.randrange(-600000, 600000, 1000),
                    in_books=some(100000), personal=some(100000), no_tds=some(400000, 0.3), late_fund=some(50000, 0.3), old_dues=some(80000, 0.3),
                    bill=some(200000, 0.3), bill_paid=rng.choice([None, "early", "late"]),
                    rate=rng.choice(RATES), opening=some(900000), bought_early=some(400000), bought_late=some(400000), sold=some(500000, 0.3))
    big = rng.choice([400000, 1500000, 4000000])
    return dict(
        salary=some(big, 0.6), interest=some(600000, 0.6), short_111A=some(big, 0.4), long_112=some(big, 0.4),
        businesses=[business(k) for k in rng.sample(["business", "business", "profession", "speculation", "specified"], rng.randrange(1, 4))],
        shop=some(3000000, 0.3), from_firm=some(500000, 0.3), old_business=some(1500000), old_speculation=some(500000, 0.3), old_specified=some(500000, 0.3),
        old_depreciation=some(1200000))


def facts(p: dict, income_year: str) -> dict:
    y = int(income_year[:4])
    late, in_time = f"{y + 1}-12-20", f"{y + 1}-05-01"
    earlier = f"{y - 1}-{y % 100:02d}"

    def business(i, b) -> dict:
        return dict(
            name=f"b{i}", kind=b["kind"], turnover=0, net_profit=b["profit"], depreciation_in_books=b["in_books"],
            not_allowed=dict(personal=b["personal"], tds_not_paid_residents=b["no_tds"]),
            employees_fund_shares=[dict(amount=b["late_fund"], due_on=f"{y}-10-15", credited_on=f"{y}-10-25")],
            also_allowed=dict(earlier_dues_now_paid=b["old_dues"]),
            unpaid_dues=[dict(kind="tax_or_duty", amount=b["bill"], paid_on={None: None, "early": in_time, "late": late}[b["bill_paid"]])],
            asset_blocks=[dict(kind="plant", rate_percent=b["rate"], opening_value=b["opening"],
                               bought=[dict(cost=b["bought_early"], put_to_use_on=f"{y}-06-01"), dict(cost=b["bought_late"], put_to_use_on=f"{y + 1}-01-10")],
                               sold=[dict(amount=b["sold"])] if b["sold"] else [])])
    return dict(
        income_year=income_year, date_of_birth="1996-05-05", filing_date=f"{y + 1}-07-20", salaries=[dict(gross_salary=p["salary"])] if p["salary"] else [],
        other_sources=dict(deposit_interest=p["interest"]), businesses=[business(i, b) for i, b in enumerate(p["businesses"])],
        presumptive=dict(businesses=[dict(name="shop", turnover=p["shop"], received_through_bank=p["shop"], received_in_cash=0)] if p["shop"] else []),
        firms=[dict(name="firm", interest=p["from_firm"], firm_is_audited=False)] if p["from_firm"] else [],
        sales=[dict(kind=kind, bought_on=day, sold_on=f"{y}-09-09", sale_price=p[pool], cost=0) for pool, kind, day in
               (("short_111A", "listed_equity", f"{y}-04-01"), ("long_112", "other_asset", "2020-05-05")) if p[pool]],
        losses_brought_forward=[dict(assessment_year=earlier, return_filed_on_time=True, business=p["old_business"], speculation=p["old_speculation"])],
        specified_losses_brought_forward=[dict(assessment_year=earlier, return_filed_on_time=True, amount=p["old_specified"])],
        depreciation_brought_forward=[dict(assessment_year=earlier, amount=p["old_depreciation"])])


def _one(b: dict, regime: str, year: str) -> tuple:
    """(profit before depreciation, depreciation, short-term gain on the block)"""
    before = b["profit"] + b["in_books"] + b["personal"] + F(b["no_tds"] * 3, 10) - b["old_dues"]
    before += b["late_fund"] if year == "2025-26" else 0  # from April 2026 the due date of the return counts, not the fund's
    before += b["bill"] if b["bill_paid"] in (None, "late") else 0
    cost = b["opening"] + b["bought_early"] + b["bought_late"]
    if b["sold"] > cost:
        return before, 0, b["sold"] - cost
    rate = min(b["rate"], 40) if regime == "new" else b["rate"]
    full, half = b["opening"] + b["bought_early"], b["bought_late"]
    from_full = min(full, b["sold"])
    return before, F((full - from_full) * rate, 100) + F((half - (b["sold"] - from_full)) * rate, 200), 0


def lowest(p: dict, regime: str, year: str) -> dict | None:
    """The tax with the losses set off in the best way, and what is carried forward. None near a surcharge limit (see `compute`). The Act does not say
    which business a loss goes against first."""
    found = [_lowest_in_order(p, regime, year, order) for order in permutations(("ordinary", "specified", "speculation"))]
    return None if None in found else min(found, key=lambda x: x["tax"])


def _lowest_in_order(p: dict, regime: str, year: str, order: tuple) -> dict | None:
    heads = {"ordinary": [F(p["from_firm"]), F(0)], "specified": [F(0), F(0)], "speculation": [F(0), F(0)]}
    slab_gain, shop, protected = 0, F(p["shop"] * 6, 100), F(0)
    if year == "2025-26":
        heads["ordinary"][0] += shop
    else:
        protected = shop
    for b in p["businesses"]:
        before, depreciation, gain = _one(b, regime, year)
        h = heads["ordinary" if b["kind"] in ("business", "profession") else b["kind"]]
        h[0], h[1], slab_gain = h[0] + before, h[1] + depreciation, slab_gain + gain
    income, loss, unabsorbed = {}, {}, F(0)
    for name, (before, depreciation) in heads.items():
        net = before - min(depreciation, max(F(0), before))
        unabsorbed += depreciation - min(depreciation, max(F(0), before))
        income[name], loss[name] = max(F(0), net), max(F(0), -net)

    def take(amount, name):
        used = min(amount, income[name])
        income[name] -= used
        return amount - used
    for name in order:  # the head first: this year's depreciation, then this year's loss
        unabsorbed = take(unabsorbed, name)
    business = loss["ordinary"]
    for name in order:
        business = take(business, name)
    speculation, specified = take(F(p["old_speculation"]), "speculation"), take(F(p["old_specified"]), "specified")

    others = {"slab": F(p["interest"] + slab_gain), "short_111A": F(p["short_111A"]), "long_112": F(p["long_112"])}
    room = sum(others.values())
    outside = min(room, business)
    business_left, room = business - outside, room - outside
    used = min(room, unabsorbed)
    outside, unabsorbed_left, room = outside + used, unabsorbed - used, room - used
    old = F(p["old_business"])
    for name in income:
        old = take(old, name)
    old_depreciation = F(p["old_depreciation"])
    for name in income:
        old_depreciation = take(old_depreciation, name)
    used = min(room, old_depreciation)
    outside, old_depreciation = outside + used, old_depreciation - used

    def tax(off_slab, off_short) -> F | None:
        slab = others["slab"] - off_slab + sum(income.values()) + protected
        r = compute(NOTHING | dict(age=30, bought_back=False, salary=p["salary"], interest=slab, short_111A=others["short_111A"] - off_short,
                                   long_112=others["long_112"] - (outside - off_slab - off_short)), regime)
        return r and r["net_tax"]
    best = _search(tax, outside, others)
    return None if best is None else {"tax": best, "business": business_left, "depreciation": unabsorbed_left, "speculation": loss["speculation"], "specified": loss["specified"],
                     "old": {"business": old, "speculation": speculation, "specified": specified, "depreciation": old_depreciation}}


def _search(tax, outside, others) -> F | None:
    """Every split on a grid, then a finer grid around the best."""
    def fits(a, b):
        return 0 <= a <= others["slab"] and 0 <= b <= others["short_111A"] and 0 <= outside - a - b <= others["long_112"]
    step, middle, best = max(others["slab"], others["short_111A"], F(12)) / 12, None, None
    while step >= 1:
        around = [(i * step, j * step) for i in range(13) for j in range(13)] if middle is None else [
            (middle[0] + i * step, middle[1] + j * step) for i in range(-4, 5) for j in range(-4, 5)]
        edges = [(outside - others["short_111A"], others["short_111A"]), (others["slab"], outside - others["slab"])]
        for a, b in around:  # points where one kind of income is fully used up
            edges += [(a, b), (a, outside - a), (a, others["short_111A"]), (others["slab"], b), (outside - b, b), (outside - b - others["long_112"], b), (a, outside - a - others["long_112"])]
        for a, b in edges:
            if fits(a, b):
                found = tax(a, b)
                if found is None:
                    return None
                if best is None or found < best:
                    best, middle = found, (a, b)
        if middle is None:
            return None
        step /= 4
    return best
