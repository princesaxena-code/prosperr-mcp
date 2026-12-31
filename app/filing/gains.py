"""Schedules CG, 112A and VDA of ITR-2: every sale in the box for its kind, from the engine's own line for it."""
from collections.abc import Iterable
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from prosperr.common import RULES, nearest
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.itr2.periods import NONE, Periods, add, in_period
from prosperr.itr2.sale_models import Sale

from .needs import Needs, put

GROUP = "Gains on sales"
SHORT, LONG, LISTED = "ScheduleCGFor23.ShortTermCapGainFor23", "ScheduleCGFor23.LongTermCapGain23", "Schedule112A.Schedule112ADtls"
FEB_2018 = date(2018, 2, 1)


class Sold(NamedTuple):
    i: int
    sale: Sale
    line: dict  # the engine's

    @property
    def improvements(self) -> int:
        return sum(x.amount for x in self.sale.improvements)

    @property
    def cost(self) -> int:
        return self.line["cost"] - self.improvements

    @property
    def before_dividend_rule(self) -> int:
        return self.line["sale_value"] - self.sale.transfer_expenses - self.line["cost"]


class Gains(NamedTuple):
    schedules: dict
    buckets: dict[str, int]  # net gain of the year at 20%, at slab rates and at 12.5%, before any set-off between them
    periods: dict[str, Periods]  # the engine's pools, by when they arose
    listed_bonds: int  # net long-term gain on listed securities other than shares: a rate code of its own


def _box(rows: Iterable[Sold]) -> dict:
    """The working that all but land has: price, cost, expenses, balance."""
    rows = list(rows)
    price, cost, better, spent = (sum(x) for x in zip(*((s.line["sale_value"], s.cost, s.improvements, s.sale.transfer_expenses) for s in rows))) if rows else (0, 0, 0, 0)
    return {"FullConsideration": price, "DeductSec48": {"AquisitCost": cost, "ImproveCost": better, "ExpOnTrans": spent, "TotalDedn": cost + better + spent}, "BalanceCG": price - cost - better - spent}


def _price_parts(n: Needs, rows: list[Sold]) -> dict:
    """Unlisted shares stand apart, as their fair value counts if it is higher."""
    unlisted = [s for s in rows if s.sale.kind == "unlisted_shares"]
    got, fair, counted = (sum(x) for x in zip(*((s.sale.sale_price, s.sale.fair_value, s.line["sale_value"]) for s in unlisted))) if unlisted else (0, 0, 0)
    if max(got, fair) != counted:
        n.cannot.append("Several sales of unlisted shares, some above and some below their fair value: the format has one total for them")
    return {"FullValueConsdRecvUnqshr": got, "FairMrktValueUnqshr": fair, "FullValueConsdSec50CA": counted, "FullValueConsdOthUnqshr": sum(s.line["sale_value"] for s in rows) - counted}


def _exempt(rows: list[Sold]) -> int:
    return sum(sum(s.line["exemptions"].values()) for s in rows)


def _taxable(rows: list[Sold]) -> int:
    return sum(s.line["taxable_gain"] for s in rows)


def _ignored(rows: list[Sold]) -> int:
    """Loss that does not count, s.94(7) and (8)."""
    return sum(s.line["gain"] - s.before_dividend_rule for s in rows)


def gains(n: Needs, t: Itr2Taxpayer, r: dict, periods: dict[str, Periods]) -> Gains:
    sold = [Sold(i, s, line) for i, (s, line) in enumerate(zip(t.sales, r["capital_gains"]["sales"]))]
    if t.withdrawn_exemptions:
        n.cannot.append("An earlier exemption that has become taxable")
    if any(s.sale.kind in ("business_undertaking", "depreciated_asset") or s.sale.special_section or s.sale.treaty or s.sale.enhanced_compensation for s in sold):
        n.cannot.append("Slump sales, assets on which depreciation was claimed, extra compensation, and sales under a special section or treaty")
    kept = [s for s in sold if not s.sale.bought_back]
    short, long = ([s for s in kept if s.line["term"] == term] for term in ("short", "long"))

    def of(rows: list[Sold], *kinds: str) -> list[Sold]:
        return [s for s in rows if s.sale.kind in kinds]
    if _ignored(long) or _ignored(of(short, "land_or_building")):
        n.cannot.append("A long-term loss that does not count because of a dividend or bonus: the format has no place for it")
    stt, short_land, bonds, listed, land = of(short, "listed_equity"), of(short, "land_or_building"), of(long, "listed_security"), of(long, "listed_equity"), of(long, "land_or_building")
    short_rest = [s for s in short if s not in stt and s not in short_land]
    long_rest = [s for s in long if s not in bonds and s not in listed and s not in land]
    back = _buybacks(n, [s for s in sold if s.sale.bought_back])

    share_rows = _listed_shares(n, listed)
    slab = _taxable(short_rest) + _taxable(short_land)
    st = {"SaleofLandBuild": {"SaleofLandBuildDtls": [_short_land(n, s) for s in short_land]},
          "EquityMFonSTT": [{"MFSectionCode": "1A", "EquityMFonSTTDtls": {**_box(stt), "LossSec94of7Or94of8": _ignored(stt), "CapgainonAssets": _taxable(stt)}}] if stt else None,
          "SaleOnOtherAssets": {**_price_parts(n, short_rest), **_box(short_rest), "LossSec94of7Or94of8": _ignored(short_rest), "CapgainonAssets": _taxable(short_rest)}, "UnutilizedStcgFlag": "X",
          "CapitalLossBuyBackShares": {"TotalCapitalLossBuyBackShares": back["STL20"] + back["STLAR"], "CapitalLossBuyBackSharesDtls": [{"Rate": k, "Amount": back[k]} for k in ("STL20", "STLAR") if back[k]]} if back["STL20"] + back["STLAR"] else None,
          "TotalSTCG": _taxable(stt) + slab + back["STL20"] + back["STLAR"]}
    lt = {"SaleofLandBuild": {"SaleofLandBuildDtls": [_long_land(n, s) for s in land], "TotalLTCGImmblPrprty": _taxable(land), "TotalExcessTax": sum(s.line.get("tax_ignored", 0) for s in land)} if land else None,
          "Proviso112Applicable": [{"Proviso112SectionCode": "22", "Proviso112Applicabledtls": {**_box(bonds), "DeductionUs54F": _exempt(bonds), "CapgainonAssets": _taxable(bonds)}}] if bonds else None,
          "SaleOfEquityShareUs112A": {"BalanceCG": _box(listed)["BalanceCG"], "DeductionUs54F": _exempt(listed), "CapgainonAssets": _taxable(listed)},
          "SaleofAssetNADtls": {"SaleofAssetNA": {**_price_parts(n, long_rest), **_box(long_rest), "DeductionUs54F": _exempt(long_rest), "CapgainonAssets": _taxable(long_rest)}}, "UnutilizedLtcgFlag": "X",
          "CapitalLossBuyBackShares": {"TotalCapitalLossBuyBackShares": back["long"]} if back["long"] else None,
          "TotalLTCG": _taxable(long) + back["long"]}
    empty = n.form.empty("ScheduleCGFor23")
    base = {"ShortTermCapGainFor23": put(empty["ShortTermCapGainFor23"], st), "LongTermCapGain23": put(empty["LongTermCapGain23"], lt), "DeducClaimInfo": _reinvested(n, kept)}
    crypto = _crypto(n, t)
    return Gains({"ScheduleCGFor23": put(empty, base) if sold or crypto else None, "Schedule112A": share_rows, "ScheduleVDA": crypto},
                 {"20": _taxable(stt) + back["STL20"], "slab": slab + back["STLAR"], "12.5": _taxable(long) + back["long"]}, periods, _taxable(bonds))


def _buybacks(n: Needs, rows: list[Sold]) -> dict[str, int]:
    """The cost of shares a company bought back is a capital loss. The format asks at which rate a short-term one stands."""
    out = {"STL20": 0, "STLAR": 0, "long": 0}
    for s in rows:
        loss = s.line["taxable_gain"]
        rate = "long" if s.line["term"] == "long" else n.ask(f"gain.{s.i}.buyback", f"Loss of Rs {-loss} on shares bought back: which rate would a gain on them bear?", group=GROUP,
                                                             choices={"STL20": "20%: listed shares, with securities transaction tax", "STLAR": "Slab rates: all others"})
        out[rate or "STLAR"] += loss
    return out


def _buyer(n: Needs, s: Sold, at: str) -> dict:
    at, count = f"{at}.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls", n.count(f"gain.{s.i}.buyers", f"Property sold on {s.sale.sold_on}: how many buyers?", GROUP, 1, 1)
    rows, left = [], s.sale.sale_price
    for b in range(count):
        def ask(key: str, label: str, place: str, b=b, **more):
            return n.ask(f"gain.{s.i}.buyer.{b}.{key}", f"Property sold on {s.sale.sold_on}, buyer {b + 1}: {label}", f"{at}.{place}", group=GROUP, **more)
        amount = left if b == count - 1 else ask("amount", "amount paid", "Amount")
        left -= amount or 0
        rows.append({"NameOfBuyer": ask("name", "name", "NameOfBuyer"), "PANofBuyer": ask("pan", "PAN (needed if tax was deducted u/s 194-IA)", "PANofBuyer", optional=True),
                     "PercentageShare": 100 if count == 1 else ask("share", "share, per cent", "PercentageShare"), "Amount": amount, "AddressOfProperty": ask("address", "address of the property", "AddressOfProperty"),
                     "StateCode": ask("state", "state of the property", "StateCode"), "CountryCode": "91", "PinCode": ask("pin", "PIN code of the property", "PinCode")})
    return {"TrnsfImmblPrprtyDtls": rows}


def _short_land(n: Needs, s: Sold) -> dict:
    box = _box([s])
    return {"DateofPurchase": _held_from(s), "DateofSale": s.sale.sold_on.isoformat(), "FullConsideration": s.sale.sale_price, "PropertyValuation": _stamp_value(n, s), "FullConsideration50C": box["FullConsideration"],
            **box["DeductSec48"], "Balance": box["BalanceCG"], "DeductionUs54B": s.line["exemptions"].get("54B", 0), "STCGonImmvblPrprty": s.line["taxable_gain"],
            "TrnsfImmblPrprty": _buyer(n, s, f"{SHORT}.SaleofLandBuild.SaleofLandBuildDtls")}


def _held_from(s: Sold) -> str:
    return (s.sale.previous_owner_bought_on or s.sale.bought_on).isoformat()


def _stamp_value(n: Needs, s: Sold) -> int | None:
    return s.sale.stamp_value or n.ask(f"gain.{s.i}.stamp", f"Property sold on {s.sale.sold_on}: value for stamp duty", f"{LONG}.SaleofLandBuild.SaleofLandBuildDtls.PropertyValuation", group=GROUP)


def _long_land(n: Needs, s: Sold) -> dict:
    box, line, sale = _box([s]), s.line, s.sale
    if not sale.stamp_value and (value := _stamp_value(n, s)) and value * 100 > sale.sale_price * 110:
        n.case.append(f"Property sold on {sale.sold_on}: the stamp value is over 110% of the price, so it changes the tax. Add it to the sale in the case")
    indexed = line.get("indexed_cost")
    out = {"FullConsideration": sale.sale_price, "DateofPurchase": _held_from(s), "DateofSale": sale.sold_on.isoformat(), "PropertyValuation": _stamp_value(n, s), "FullConsideration50C": box["FullConsideration"],
           "AquisitCost": s.cost, "AquisitCostIndex": 0, "ExpOnTrans": sale.transfer_expenses, "TotalDedn": box["DeductSec48"]["TotalDedn"], "Balance": box["BalanceCG"],
           "ExemptionOrDednUs54": {"ExemptionOrDednUs54Dtls": [{"ExemptionSecCode": k, "ExemptionAmount": v} for k, v in line["exemptions"].items() if v], "ExemptionGrandTotal": _exempt([s])},
           "LTCGonImmvblPrprty": line["taxable_gain"], "TrnsfImmblPrprty": _buyer(n, s, f"{LONG}.SaleofLandBuild.SaleofLandBuildDtls")}
    better = [_improvement(i, x, sale) for i, x in enumerate(sale.improvements)]
    better_indexed = sum(x["CostOfImpIndex"] for x in better)
    if better:
        out["CostOfImprovements"] = {"CostOfImprovementsDtls": better, "TotalImprovecost": s.improvements, "TotalindexImprovecost": better_indexed}
    if indexed is not None:  # bought before 23 July 2024: tax with indexation is worked out beside
        rest = box["FullConsideration"] - sale.transfer_expenses - indexed
        now, old = _tax(max(0, line["taxable_gain"]), 125), _tax(line["indexed_gain"], 200)
        out |= {"AquisitCostIndex": indexed - better_indexed, "TotalDednForEiB": indexed + sale.transfer_expenses, "BalanceForEiB": max(0, rest), "LTCGonImmvblPrprtyBE": max(0, rest - _exempt([s])), "TaxSec1121aiiB": now,
                "TaxSec1121a": old, "ExcessAmtSec1121a": line["tax_ignored"]}
    return out


def _tax(gain: int, per_mille: int) -> int:
    return (gain * per_mille + 500) // 1000


def _year(d: date) -> int:
    return d.year if d.month > 3 else d.year - 1


def _improvement(i: int, x, sale: Sale) -> dict:
    index = RULES["capital_gains"]["cost_inflation_index"]
    year = _year(x.spent_on)
    return {"slno": i + 1, "ImproveCost": x.amount, "ImproveDate": f"{year}-{(year + 1) % 100:02d}", "CostOfImpIndex": nearest(Fraction(x.amount * index[str(_year(sale.sold_on))], index[str(year)]))}


def _listed_shares(n: Needs, rows: list[Sold]) -> dict | None:
    """Schedule 112A. Shares bought from February 2018 go in one line, as the format allows; older ones each need a line with the ISIN."""
    if not rows:
        return None
    old = [s for s in rows if _before_2018(n, s)]
    new = [s for s in rows if s not in old]
    lines = []
    if new:
        box = _box(new)
        spent = box["DeductSec48"]
        lines.append(_share_line("AE", "INNOTREQUIRD", "CONSOLIDATED", 0, 0, 0, box["FullConsideration"], spent["AquisitCost"] + spent["ImproveCost"], 0, spent["ExpOnTrans"]))
    for s in old:
        def ask(key: str, label: str, place: str, s=s):
            return n.ask(f"gain.{s.i}.{key}", f"Shares bought before February 2018, sold for Rs {s.sale.sale_price}: {label}", f"{LISTED}.{place}", group=GROUP)
        units = ask("units", "number of shares or units", "NumSharesUnits")
        each = [round(x / units, 4) if units else None for x in (s.line["sale_value"], s.sale.fair_value_2018)]
        lines.append({**_share_line("BE", ask("isin", "ISIN", "ISINCode"), ask("name", "name", "ShareUnitName"), units, *each, s.line["sale_value"], s.sale.cost, s.sale.fair_value_2018, s.sale.transfer_expenses)})
    total = {f"{name}112A": sum(x[key] for x in lines) for name, key in (("SaleValue", "TotSaleValue"), ("CostAcqWithoutIndx", "CostAcqWithoutIndx"), ("AcquisitionCost", "AcquisitionCost"), ("LTCGBeforelowerB1B2", "LTCGBeforelowerB1B2"),
                                                                       ("FairMktValueCapAst", "TotFairMktValueCapAst"), ("ExpExclCnctTransfer", "ExpExclCnctTransfer"), ("Deductions", "TotalDeductions"), ("Balance", "Balance"), ("TotalBalance", "Balance"))}
    return {"Schedule112ADtls": lines, **total}


def _before_2018(n: Needs, s: Sold) -> bool:
    if got := s.sale.previous_owner_bought_on or s.sale.bought_on:
        return got < FEB_2018
    if s.sale.fair_value_2018:
        return True
    return n.ask(f"gain.{s.i}.old", f"Listed shares held over a year, sold for Rs {s.sale.sale_price}: was any of them bought before 1 February 2018?", group=GROUP, choices={"N": "No", "Y": "Yes"}) == "Y"


def _share_line(when: str, isin, name, units, price, fair_each, sale: int, cost: int, fair: int, spent: int) -> dict:
    lower = min(sale, fair)
    counted = max(cost, lower)
    return {"ShareOnOrBefore": when, "ISINCode": isin, "ShareUnitName": name, "NumSharesUnits": units, "SalePricePerShareUnit": price, "TotSaleValue": sale, "CostAcqWithoutIndx": counted, "AcquisitionCost": cost, "LTCGBeforelowerB1B2": lower,
            "FairMktValuePerShareunit": fair_each, "TotFairMktValueCapAst": fair, "ExpExclCnctTransfer": spent, "TotalDeductions": counted + spent, "Balance": sale - counted - spent}


def _reinvested(n: Needs, rows: list[Sold]) -> dict | None:
    """Table D: the new house, land or bonds behind each exemption."""
    out, total = {}, 0
    for s in rows:
        for section, amount in s.line["exemptions"].items():
            put_in = [x for x in s.sale.reinvestments if x.section == section]
            if not amount:
                continue
            if len(put_in) > 1:
                n.cannot.append(f"Two investments u/s {section} for one sale")
            x, key, at = put_in[0], f"gain.{s.i}.{section}", f"ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs{section}"
            bought = x.bought_on.isoformat() if x.bought_on and x.spent else None
            row = {"DateofTransfer": s.sale.sold_on.isoformat(), "AmtDeducted": amount}
            if section == "54EC":
                row |= {"AmtInvested": x.spent, "DateofInvestment": bought}
            else:
                row |= {"CostofNewAgriLand" if section == "54B" else "CostofNewResHouse": x.spent, "DateofPurchase": bought, "AmtDeposited": x.deposited}
                if x.deposited:
                    label = f"Capital Gains Account, Rs {x.deposited}"
                    row |= {"DepositDate": n.ask(f"{key}.date", f"{label}: date of deposit", f"{at}.DepositDate", group=GROUP), "AccountNo": n.ask(f"{key}.account", f"{label}: account number", f"{at}.AccountNo", group=GROUP),
                            "IFSC": n.ask(f"{key}.ifsc", f"{label}: IFSC", f"{at}.IFSC", group=GROUP)}
            out.setdefault(f"DeducClaimDtlsUs{section}", []).append(row)
            total += amount
    return {**out, "TotDeductClaim": total} if out else None


def _crypto(n: Needs, t: Itr2Taxpayer) -> dict | None:
    at, rows = "ScheduleVDA.ScheduleVDADtls", []
    for i, c in enumerate(t.crypto_sales):
        label = f"Crypto sold for Rs {c.sale_price}"
        rows.append({"DateofAcquisition": n.ask(f"crypto.{i}.bought", f"{label}: date it was bought", f"{at}.DateofAcquisition", group=GROUP), "DateofTransfer": c.sold_on and c.sold_on.isoformat(), "HeadUndIncTaxed": "CG",
                     "AcquisitionCost": c.cost, "ConsidReceived": c.sale_price, "IncomeFromVDA": max(0, c.sale_price - c.cost)})
    return {"ScheduleVDADtls": rows, "TotIncCapGain": sum(x["IncomeFromVDA"] for x in rows)} if rows else None


def crypto_periods(t: Itr2Taxpayer) -> Periods:
    return add(NONE, *(in_period(max(0, c.sale_price - c.cost), c.sold_on) for c in t.crypto_sales))
