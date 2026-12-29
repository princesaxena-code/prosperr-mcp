"""ITR-2 tax of a resident for income of 2026-27, from the 2025 Act and the Finance Act 2026. Nothing here is taken from the engine."""
from fractions import Fraction as F

NEW_SLABS = [(400000, 0), (800000, 5), (1200000, 10), (1600000, 15), (2000000, 20), (2400000, 25), (None, 30)]
EXEMPT = {30: 250000, 65: 300000, 85: 500000}  # old regime, by age
BORN = {30: "1996-05-05", 65: "1961-05-05", 85: "1941-05-05"}
SURCHARGE = [(50000000, 37), (20000000, 25), (10000000, 15), (5000000, 10)]
GAINS = {"short_111A": F(20), "long_112": F(25, 2), "long_112A": F(25, 2)}  # in the order that uses up the exemption
NOTHING = dict.fromkeys(("salary", "pension", "interest", "dividend", "short_slab", *GAINS, "lottery", "crypto", "unexplained", "paid_80c"), 0)


def person(rng) -> dict:
    """Whole thousands, so that rounding total income to Rs 10 plays no part."""
    def some(limit, chance):
        return rng.randrange(0, limit, 1000) if rng.random() < chance else 0
    p = NOTHING | dict(age=rng.choice([30, 30, 65, 85]), bought_back=rng.random() < 0.3)
    if rng.random() < 0.25:  # salary alone, near a limit
        return p | dict(salary=rng.choice([575000, 1200000, 1275000, 5050000, 5075000, 10075000, 20075000, 50050000]) + rng.randrange(0, 300000, 1000))
    big = rng.choice([300000, 1000000, 3000000, 8000000, 60000000])
    return p | dict(salary=some(big, 0.8), pension=rng.choice([0, 0, 0, 30000, 60000, 90000, 300000]), interest=some(400000, 0.5), dividend=some(big, 0.35),
                    short_slab=some(big // 3, 0.2), short_111A=some(big // 2, 0.3), long_112=some(big // 2, 0.3), long_112A=some(big // 2, 0.4),
                    lottery=some(big // 4, 0.15), crypto=some(big // 4, 0.1), unexplained=some(big // 4, 0.1), paid_80c=some(250000, 0.5))


def facts(p: dict) -> dict:
    """The same person as the engine takes them."""
    def sale(kind, bought_on, gain, **more):
        return [dict(kind=kind, bought_on=bought_on, sold_on="2026-09-09", sale_price=gain + 50000, cost=50000, **more)] if gain else []
    share = dict(bought_back=p["bought_back"], promoter=False)
    return dict(
        income_year="2026-27", date_of_birth=BORN[p["age"]], filing_date="2027-07-20", salaries=[dict(gross_salary=p["salary"])] if p["salary"] else [],
        sales=[*sale("listed_equity", "2026-04-01", p["short_111A"], **share), *sale("listed_equity", "2020-05-05", p["long_112A"], **share),
               *sale("other_asset", "2020-05-05", p["long_112"]), *sale("other_asset", "2026-01-01", p["short_slab"])],
        crypto_sales=[dict(sale_price=p["crypto"], cost=0)] if p["crypto"] else [], deductions=dict(section_80c=p["paid_80c"]),
        other_sources=dict(deposit_interest=p["interest"], dividend=p["dividend"], family_pension=p["pension"],
                           flat_rate_income=[dict(kind=k, amount=p[k]) for k in ("lottery", "unexplained") if p[k]]))


def _slab_tax(income, slabs) -> F:
    tax, low = F(0), 0
    for top, percent in slabs:
        tax, low = tax + F(max(0, min(income, top or income) - low) * percent, 100), top or low
    return tax


def _rate(income, new: bool) -> int:
    rate = next((r for limit, r in SURCHARGE if income > limit), 0)
    return min(rate, 25) if new else rate


def compute(p: dict, regime: str) -> dict | None:
    """None just above a surcharge limit with mixed income: the Act does not say which income the relief leaves out."""
    new = regime == "new"
    slabs = NEW_SLABS if new else [(EXEMPT[p["age"]], 0), (500000, 5), (1000000, 20), (None, 30)]
    normal = max(0, p["salary"] - (75000 if new else 50000)) + p["interest"] + p["dividend"] + p["short_slab"]
    normal += p["pension"] - min(F(p["pension"], 3), 25000 if new else 15000)  # s.93(1)(d)
    if not new:  # s.123, and s.153 for a senior citizen
        normal -= min(normal, min(p["paid_80c"], 150000) + (min(p["interest"], 50000) if p["age"] >= 60 else 0))
    gains = sum(p[k] for k in GAINS)
    total = normal + gains + p["lottery"] + p["crypto"] + p["unexplained"]

    unused, on_gains = max(0, slabs[0][0] - normal), {}
    for k, percent in GAINS.items():
        used = min(unused, p[k])
        unused -= used
        on_gains[k] = max(0, p[k] - used - (125000 if k == "long_112A" else 0)) * percent / 100  # s.198(2)
    slab_tax, unexplained = _slab_tax(normal, slabs), F(p["unexplained"] * 30, 100)
    tax = slab_tax + sum(on_gains.values()) + F((p["lottery"] + p["crypto"]) * 30, 100) + unexplained
    if new:  # s.156(2), (3)
        rebate = min(slab_tax, 60000 if total <= 1200000 else max(0, tax - (total - 1200000)))
    else:  # s.156(1), s.198(7)
        rebate = min(tax - on_gains["long_112A"], 12500) if total <= 500000 else 0
    tax -= rebate

    mixed, limit = total != normal or p["dividend"], next((x for x, _ in SURCHARGE if total > x), None)
    rate = _rate(total, new)
    if rate > 15:  # above 15% only for income other than dividends and gains
        rate = max(15, _rate(total - p["dividend"] - gains, new))
    limited = sum(on_gains.values()) + (slab_tax * p["dividend"] / normal if normal else 0)
    surcharge = (tax - unexplained - limited) * rate / 100 + limited * min(rate, 15) / 100 + unexplained / 4
    if limit and mixed and total < limit * 1.16:
        return None
    if limit and not mixed:  # FA 2026 s.3(5)
        at_limit = _slab_tax(limit, slabs) * (100 + _rate(limit, new)) / 100
        surcharge = max(0, min(surcharge, at_limit + total - limit - tax))
    return {"total_income": total, "tax_after_rebate": tax, "surcharge": surcharge, "net_tax": (tax + surcharge) * 104 / 100}
