"""Dates that the case may lack: when dividends and winnings came in, and when crypto was sold. The portal wants them by period, and interest u/s 234C depends on them."""
from .needs import Needs

GROUP = "Dividends"
YEAR = ("2025-04-01", "2026-03-31")  # the only year whose format is published so far
PERIODS = ("1 April to 15 June", "16 June to 15 September", "16 September to 15 December", "16 December to 15 March", "16 to 31 March")


def quarters(parts) -> dict:
    return dict(zip(("Upto15Of6", "Upto15Of9", "Up16Of9To15Of12", "Up16Of12To15Of3", "Up16Of3To31Of3"), parts))


def with_dates(n: Needs, inputs: dict) -> dict:
    """The inputs with every date the file needs. What the case lacks is asked for, so that interest and file agree."""
    inputs = _with_dividend_dates(n, inputs)
    other = inputs.get("other_sources") or {}
    crypto = [_dated(n, x, "sold_on", f"crypto.{i}.sold", f"Crypto sold for Rs {x['sale_price']}: date of sale") for i, x in enumerate(inputs.get("crypto_sales") or [])]
    won = [_dated(n, x, "received_on", f"won.{i}", f"Income of Rs {x['amount']} from {x['kind'].replace('_', ' ')}: date it was received") for i, x in enumerate(other.get("flat_rate_income") or [])]
    return {**inputs, **({"crypto_sales": crypto} if crypto else {}), **({"other_sources": {**other, "flat_rate_income": won}} if won else {})}


def _dated(n: Needs, x: dict, field: str, key: str, label: str) -> dict:
    return x if x.get(field) else {**x, field: n.ask(key, label, group="Dates", kind="date", within=YEAR)}


def _with_dividend_dates(n: Needs, inputs: dict) -> dict:
    """The inputs with the dividend split by period, asked for if the case does not have it. The last period takes what is left."""
    other = inputs.get("other_sources") or {}
    total = other.get("dividend") or 0
    if not total or other.get("dividend_by_period"):
        return inputs
    parts = [n.ask(f"dividend.{i}", f"Dividend received from {when} (Rs {total} in the year; the rest is taken as received from {PERIODS[-1]})", group=GROUP, kind="amount") for i, when in enumerate(PERIODS[:-1])]
    if None in parts:
        return inputs
    if sum(parts) > total:
        n.case.append(f"Dividends by period add up to more than the Rs {total} in the case")
        return inputs
    return {**inputs, "other_sources": {**other, "dividend_by_period": [*parts, total - sum(parts)]}}
