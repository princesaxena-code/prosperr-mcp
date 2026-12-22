"""Random gains, losses and flat-rate income, added to a random ITR-2 taxpayer."""
from datetime import date, timedelta

from prosperr.itr2.models import Itr2Taxpayer
from prosperr.itr2.source_models import ANYONE, FLAT_RATE, INDIVIDUAL_ONLY, RESIDENT_ONLY

from .invented import itr2_taxpayer

KINDS = ("listed_equity", "listed_security", "debt_fund_or_unlisted_bond", "land_or_building", "unlisted_shares", "other_asset")


def _day(rng, start, end):
    return start + timedelta(days=rng.randrange((end - start).days + 1))


def _sale(rng, scale: int, resident: bool) -> dict:
    kind, sold = rng.choice(KINDS), _day(rng, date(2025, 4, 1), date(2026, 3, 31))
    s = dict(kind=kind, sold_on=sold, bought_on=_day(rng, date(2003, 4, 1), sold), sale_price=rng.randrange(scale), cost=rng.randrange(scale))
    if kind == "land_or_building" and rng.random() < 0.5:
        s |= dict(cost=s["cost"] // 3, improvements=[dict(spent_on=_day(rng, date(2003, 4, 1), sold), amount=rng.randrange(scale // 10))])
    if not resident and rng.random() < 0.25:
        s["treaty"] = dict(rate_percent=rng.choice([0, 10, 15]), has_residency_certificate=True)
    elif not resident and kind == "other_asset":
        s["special_section"] = rng.choice(["115AC", "115AD", "115E"])
    return s


def with_gains(rng, resident: bool = True) -> Itr2Taxpayer:
    t = itr2_taxpayer(rng)
    scale = rng.choice([300000, 3000000, 60000000])
    kinds = [k for k in FLAT_RATE if k in ANYONE or (k in RESIDENT_ONLY) == resident]
    more = dict(
        sales=[_sale(rng, scale, resident) for _ in range(rng.randrange(6))],
        crypto_sales=[dict(sale_price=rng.randrange(scale), cost=rng.randrange(scale)) for _ in range(rng.choice([0, 0, 1, 2]))],
        losses_brought_forward=[dict(
            assessment_year=y, return_filed_on_time=rng.random() < 0.9, short_term=rng.choice([0, rng.randrange(scale)]),
            long_term=rng.choice([0, rng.randrange(scale)]), house_property=rng.choice([0, 0, rng.randrange(400000)]))
            for y in rng.sample(["2018-19", "2020-21", "2023-24", "2025-26"], rng.choice([0, 0, 1, 2]))],
        other_sources=t.other_sources.model_dump() | dict(
            other_expenses=rng.choice([0, 0, rng.randrange(2000000)]), race_horse_receipts=rng.choice([0, 0, rng.randrange(900000)]),
            race_horse_expenses=rng.choice([0, 0, rng.randrange(900000)]),
            flat_rate_income=[dict(kind=rng.choice(kinds), amount=rng.randrange(scale)) for _ in range(rng.choice([0, 0, 1, 2]))]))
    if rng.random() < 0.3:
        more["salaries"] = []
    return Itr2Taxpayer(**(t.model_dump() | more | {"residence": "resident" if resident else "non_resident"}))


def with_minimum_tax(rng) -> Itr2Taxpayer:
    """A resident with royalties, so that minimum tax can apply, start-up shares and minimum tax credit."""
    t = with_gains(rng)
    royalty = rng.randrange(200000, 700000)
    pay = rng.choice([400000, 1500000, 4300000, 9000000, 19000000, 49000000]) + rng.randrange(800000)
    more = dict(
        agricultural_income=rng.choice([0, 0, 0, 300000]), other_sources=t.other_sources.model_dump() | dict(other=royalty),
        salaries=[dict(gross_salary=pay)], deductions=dict(section_80c=rng.choice([0, 150000]), section_80qqb=rng.randrange(royalty), section_80rrb=rng.randrange(400000),
                        claim_royalties_despite_minimum_tax=rng.random() < 0.7),
        house_properties=[dict(kind="let_out", annual_rent=100000, loan_interest=rng.choice([0, 300000]))],
        minimum_tax_credits=[dict(assessment_year="2023-24", amount=rng.randrange(90000))] if rng.random() < 0.4 else [],
        startup_shares=dict(value_taxed_this_year=rng.choice([0, rng.randrange(pay)]), earlier_tax_now_due=rng.choice([0, 0, 40000])))
    return Itr2Taxpayer(**(t.model_dump() | more))


def _shared(rng, scale: int) -> dict:
    """Income received through, or belonging to, someone else."""
    def some(low=0):
        return rng.choice([0, 0, rng.randrange(low, scale)])
    return dict(house_property=some(-200000), other_sources=some(), dividend=some(), short_term_slab=some(-scale), short_term_111A=some(-scale),
                long_term_112=some(-scale), long_term_112A=some(-scale), crypto=rng.choice([0, 0, 0, rng.randrange(scale)]))


def with_everything(rng) -> Itr2Taxpayer:
    """Any status and residence, with income of others, pass-through and shared income, and relief for foreign tax."""
    status, residence = rng.choice(["individual", "huf"]), rng.choice(["resident", "not_ordinarily_resident", "non_resident"])
    t = with_gains(rng, resident=residence != "non_resident")
    scale, more = rng.choice([200000, 4000000]), dict(status=status, residence=residence)
    if status == "huf":
        more |= dict(salaries=[], other_sources=t.other_sources.model_dump() | dict(
            family_pension=0, deposit_interest=rng.randrange(6000000),
            flat_rate_income=[x for x in t.other_sources.model_dump()["flat_rate_income"] if x["kind"] not in INDIVIDUAL_ONLY]))
        more["sales"] = [x | dict(special_section=None if x["special_section"] != "115AC" else "115AC") for x in t.model_dump()["sales"]]
    else:
        more["income_of_others"] = [dict(whose=w, salary=rng.choice([0, rng.randrange(scale)]) if w == "spouse" else 0, **_shared(rng, scale))
                                    for w in rng.sample(["spouse", "minor_child"], rng.choice([0, 1, 2]))]
        if residence != "non_resident" and rng.random() < 0.3:
            more["spouse_income_5a"] = _shared(rng, scale)
    if residence != "non_resident" and rng.random() < 0.3:
        more["pass_through"] = [dict(source="investment_fund", **_shared(rng, scale))]
    if residence == "resident" and rng.random() < 0.4:
        more["foreign_income"] = [dict(country="X", income=rng.randrange(scale), tax_paid=rng.randrange(scale), treaty_country=rng.random() < 0.5)]
    sources = more.get("other_sources", t.other_sources.model_dump())
    sources["trust_repayments"] = [dict(repaid_so_far=rng.randrange(scale), issue_price=rng.randrange(scale))] if rng.random() < 0.2 else []
    if residence == "non_resident":
        sources["treaty_income"] = [dict(kind="interest", amount=rng.randrange(scale), treaty=dict(
            rate_percent=rng.choice([10, 12.5, 15]), has_residency_certificate=True)) for _ in range(rng.choice([0, 1, 2]))]
    more["other_sources"] = sources
    return Itr2Taxpayer(**(t.model_dump() | more))
