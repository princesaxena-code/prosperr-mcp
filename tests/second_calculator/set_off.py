"""Searches for the cheapest way to set losses off (s.70, 71, 74) by splitting each loss freely between incomes, then moving parts of it
while that lowers the tax. The Act does not say which loss goes first, so one loss can also take another's place. Unlike the engine, the
search knows nothing about which splits are likely to be good."""
from prosperr.common import round10
from prosperr.itr2.rates import special
from prosperr.itr2.tax import Income, Person, tax_lines

SOLD_AS = {"short_term_slab": ("other_asset", None), "short_term_111A": ("listed_equity", None),
           "long_term_112": ("other_asset", "2020-01-01"), "long_term_112A": ("listed_equity", "2020-01-01")}
ALLOWED = {"house": ("salary", *SOLD_AS), "short_term": tuple(SOLD_AS), "long_term": ("long_term_112", "long_term_112A")}
AGE_35 = Person(35)


def _any_case(rng) -> dict:
    regime = rng.choice(["new", "old"])
    return dict(
        regime=regime, farm=rng.choice([0, 0, 6000, 150000, 400000, 900000]),
        incomes={"salary": rng.choice([0, 300000, 900000, 1300000, 2500000, 5100000, 10200000, 21000000]) + rng.randrange(400000)}
        | {pool: rng.choice([0, rng.randrange(1000000), rng.randrange(6000000)]) for pool in SOLD_AS},
        losses={"house": rng.choice([0, rng.randrange(200000)]) if regime == "old" else 0,  # s.115BAC(2): not in the new regime
                "short_term": rng.choice([0, rng.randrange(3000000)]), "long_term": rng.choice([0, rng.randrange(2000000)])})


def _near_the_new_rebate_limit(rng) -> dict:
    """Farm income, and slab income that the losses can bring down to Rs 12 lakh."""
    incomes = _any_case(rng)["incomes"] | {"salary": 1200000 + rng.randrange(-600000, 300000), "short_term_slab": rng.randrange(1000000)}
    long_term_gains = incomes["long_term_112"] + incomes["long_term_112A"]
    return dict(regime="new", farm=rng.choice([6000, 150000, 400000, 900000, 2000000]), incomes=incomes, losses={
        "house": 0, "short_term": rng.randrange(1000000), "long_term": rng.choice([rng.randrange(2000000), long_term_gains + rng.randrange(1000000)])})


def _below_the_old_rebate_limit(rng) -> dict:
    """Losses that leave Rs 2.5 lakh to 5 lakh, where the rebate covers the tax on some gains and not on others."""
    incomes = {"salary": rng.randrange(300000)} | {pool: rng.choice([0, rng.randrange(900000)]) for pool in SOLD_AS}
    house, long_term = rng.choice([0, rng.randrange(200000)]), rng.choice([0, rng.randrange(400000)])
    return dict(regime="old", farm=rng.choice([0, 0, 150000]), incomes=incomes, losses={
        "house": house, "long_term": long_term, "short_term": max(0, sum(incomes.values()) - house - long_term - rng.randrange(250000, 500000))})


def random_case(rng) -> dict:
    return rng.choice([_any_case, _near_the_new_rebate_limit, _below_the_old_rebate_limit])(rng)


def taxpayer(case: dict, income_year: str = "2025-26") -> dict:
    """The same facts as the engine takes them, apart from the date of birth and the filing date."""
    sales = [dict(kind=kind, bought_on=bought or f"{income_year[:4]}-07-01", sold_on=f"{income_year[:4]}-08-01", sale_price=case["incomes"][pool], cost=0, fair_value_2018=0)
             for pool, (kind, bought) in SOLD_AS.items() if case["incomes"][pool]]
    house, standard_deduction = case["losses"]["house"], 75000 if case["regime"] == "new" else 50000
    return dict(income_year=income_year, filing_date=f"{int(income_year[:4]) + 1}-07-20", gross=case["incomes"]["salary"] + standard_deduction, sales=sales, agricultural_income=case["farm"],
                house_properties=[dict(kind="self_occupied", loan_interest=house)] if house else [],
                losses_brought_forward=[dict(assessment_year="2024-25", return_filed_on_time=True, short_term=case["losses"]["short_term"],
                                             long_term=case["losses"]["long_term"])])


def _left(case: dict, split: dict) -> dict:
    left = dict(case["incomes"])
    for (_, income), amount in split.items():
        left[income] -= amount
    return left


def _tax(case: dict, split: dict) -> int:
    left, regime = _left(case, split), case["regime"]
    gains = tuple(special(k, v, regime) for k, v in left.items() if k not in ("salary", "short_term_slab") and v)
    slab = left["salary"] + left["short_term_slab"]
    return tax_lines(Income(round10(slab + sum(g.amount for g in gains)), 0, case["farm"], gains), regime, AGE_35)["tax_with_cess"]


def _first_split(rng, case: dict) -> dict:
    split, left = {}, dict(case["incomes"])
    for loss in rng.sample(sorted(ALLOWED), 3):
        amount = case["losses"][loss]
        for income in rng.sample(ALLOWED[loss], len(ALLOWED[loss])):
            split[loss, income] = used = min(amount, left[income])
            left[income] -= used
            amount -= used
    return split


def _with_long_term_refitted(case: dict, split: dict) -> dict:
    """The long-term loss gives way where the other losses took its place, and must be used wherever there is still room (s.74(1)(b))."""
    split, left = dict(split), _left(case, split)
    unused = case["losses"]["long_term"] - sum(split["long_term", income] for income in ALLOWED["long_term"])
    for income in ALLOWED["long_term"]:
        if left[income] < 0:
            back = min(-left[income], split["long_term", income])
            split["long_term", income] -= back
            left[income] += back
            unused += back
    for income in ALLOWED["long_term"]:
        more = min(unused, max(0, left[income]))
        split["long_term", income] += more
        unused -= more
    return split


def _allowed(case: dict, split: dict) -> bool:
    """No income below zero, and no short-term loss left over while there are gains to use it on (s.74(1)(a))."""
    left = _left(case, split)
    all_used = sum(split["short_term", income] for income in SOLD_AS) == case["losses"]["short_term"]
    return min(left.values()) >= 0 and (all_used or not any(left[income] for income in SOLD_AS))


def lowest_tax(rng, case: dict, starts: int = 3) -> int:
    found = []
    for _ in range(starts):
        split = _first_split(rng, case)
        tax, step = _tax(case, split), 1000000
        while step >= 10:
            moved = False
            for loss, incomes in ALLOWED.items():
                for source in incomes:
                    for target in incomes:
                        part = min(step, split[loss, source])
                        if source == target or not part:
                            continue
                        other = _with_long_term_refitted(
                            case, split | {(loss, source): split[loss, source] - part, (loss, target): split[loss, target] + part})
                        if _allowed(case, other) and (lower := _tax(case, other)) < tax - 1:
                            split, tax, moved = other, lower, True
            step = step if moved else step // 4
        found.append(tax)
    return min(found)
