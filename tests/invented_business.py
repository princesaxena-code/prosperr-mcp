"""Random taxpayers with a business, for comparing ITR-3 and ITR-4 with the department's offline utility."""
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.itr4_models import Itr4Taxpayer
from tests.invented import itr1_taxpayer
from tests.invented_gains import with_gains, with_minimum_tax


def presumptive(rng, status: str) -> dict:
    """One kind of presumptive income: a business, a profession or goods carriages."""
    def declared(least):
        return rng.choice([None, int(least) + rng.randrange(1, 900000)])
    kind = rng.choice(["business", "carriages"] if status != "individual" else ["business", "profession", "carriages"])
    if kind == "business":
        turnover = rng.choice([rng.randrange(100000, 20000000), rng.randrange(20000000, 30000000)])
        cash = rng.randrange(turnover // (21 if turnover > 20000000 else 2))
        bank = rng.randrange(turnover - cash)
        return dict(businesses=[dict(name="a", turnover=turnover, received_in_cash=cash, received_through_bank=bank, declared_profit=declared(turnover * 0.08))])
    if kind == "profession":
        receipts = rng.choice([rng.randrange(100000, 5000000), rng.randrange(5000000, 7500000)])
        return dict(professions=[dict(name="a", receipts=receipts, received_in_cash=rng.randrange(receipts // 21), declared_profit=declared(receipts // 2 + 1))])
    vehicles = [dict(registration=str(i), gross_weight_kg=rng.choice([7500, 12000, 16000, 28000, 49000]), months_owned=rng.randrange(1, 13)) for i in range(rng.randrange(1, 9))]
    return dict(goods_carriages=vehicles)


def itr4_taxpayer(rng, status: str = "individual") -> Itr4Taxpayer:
    t = itr1_taxpayer(rng).model_dump(exclude_unset=True)
    if status != "individual":
        t |= {"salaries": []}
        t["other_sources"]["family_pension"] = 0
    if status == "firm":
        t["relief_section_89"] = 0
        t["house_properties"] = [h for h in t["house_properties"] if h["kind"] == "let_out"]
    t["deductions"] |= {"section_80cch": 0, "section_80cch_government": 0, "section_80gga": 0}  # 80CCH: see test_known_differences_in_itr1
    return Itr4Taxpayer(**t, status=status, presumptive=presumptive(rng, status))


KINDS_OF_BLOCK = (("plant", 15), ("plant", 30), ("plant", 40), ("building", 5), ("building", 10), ("building", 40), ("furniture", 10), ("intangible", 25), ("ship", 20))


def _block(rng, kind: str, rate: int, scale: int) -> dict:
    bought = [dict(cost=rng.randrange(scale), put_to_use_on=rng.choice(["2025-05-01", "2025-10-02", "2025-10-05", "2026-02-01"])) for _ in range(rng.randrange(3))]
    sold = [dict(amount=rng.randrange(scale))] if rng.random() < 0.4 else []
    return dict(kind=kind, rate_percent=rate, opening_value=rng.randrange(scale), bought=bought, sold=sold, nothing_left=bool(sold) and rng.random() < 0.3)


def _business(rng, kind: str, scale: int) -> dict:
    profit = rng.randrange(-scale // 2, scale)
    more = {}
    if kind == "business":
        blocks = [_block(rng, *x, max(10, scale // 4)) for x in rng.sample(KINDS_OF_BLOCK, rng.randrange(4))]
        more = dict(asset_blocks=blocks, depreciation_in_books=rng.choice([0, rng.randrange(scale // 5)]),
                    not_allowed=dict(personal=rng.randrange(scale // 10)) if rng.random() < 0.3 else {})
    return dict(name=kind, kind=kind, turnover=rng.randrange(1, 9000000), net_profit=profit, cash_over_5_percent=False) | more


def itr3_taxpayer(rng, make=with_gains) -> Itr3Taxpayer:
    """An ITR-2 taxpayer with any mix of businesses, presumptive income, a firm's interest, and losses of earlier years."""
    t = make(rng).model_dump(exclude={"has_business_income"})
    scale = rng.choice([300000, 3000000, 30000000])

    def some(chance=0.4):
        return rng.randrange(scale) if rng.random() < chance else 0
    t["businesses"] = [_business(rng, kind, scale) for kind, chance in (("business", 0.8), ("speculation", 0.4), ("specified", 0.3)) if rng.random() < chance]
    if rng.random() < 0.3:
        t["presumptive"] = presumptive(rng, "individual")
    if rng.random() < 0.3:
        t["firms"] = [dict(name="f", interest=some(), pay=some(), firm_is_audited=rng.random() < 0.5)]
    for y in t["losses_brought_forward"]:
        y |= dict(business=some(), speculation=some())
    t["specified_losses_brought_forward"] = [dict(assessment_year="2016-17", amount=some(1), return_filed_on_time=True)] if rng.random() < 0.2 else []
    t["depreciation_brought_forward"] = [dict(assessment_year="2012-13", amount=some(1))] if rng.random() < 0.3 else []
    return Itr3Taxpayer(**t)


def with_units(rng) -> Itr3Taxpayer:
    """In the old regime, deductions on the profits of units, s.35AD and royalties, so that minimum tax can apply. Needs an audit, for s.80JJAA."""
    t = itr3_taxpayer(rng, with_minimum_tax).model_dump(exclude_unset=True)
    profit = rng.randrange(500000, 30000000)
    plant = dict(kind="plant", rate_percent=15, bought=[dict(cost=rng.randrange(profit // 2), put_to_use_on="2025-06-01", for_specified_business=True)])
    t["businesses"] = [dict(name="main", kind="business", turnover=150000000, net_profit=profit, cash_over_5_percent=False)] + [
        dict(name="cold", kind="specified", turnover=1000000, net_profit=rng.randrange(profit), cash_over_5_percent=False, asset_blocks=[plant])] * (rng.random() < 0.4)
    kinds = rng.sample(["power", "north_east", "biodegradable_waste"], rng.randrange(3))
    began = {"power": "2016-06-01", "north_east": "2016-06-01", "biodegradable_waste": "2023-06-01"}
    t["unit_profits"] = [dict(kind=k, profit=rng.randrange(profit // 2), began_on=began[k], claim_number=3, audit_report_filed=True) for k in kinds]
    if rng.random() < 0.4:
        t["sez_units"] = [dict(began_on="2017-06-01", profit=rng.randrange(profit), export_turnover=80, total_turnover=100)]
    if rng.random() < 0.4:
        t |= dict(new_employees=[dict(year_number=1, pay=rng.randrange(3000000))], new_employees_report_filed=True)
    return Itr3Taxpayer(**t)
