"""Portal checks that both forms share."""
from .sums import added, at, listed


def settled(paid: dict, liability: int, refund: int, r: dict) -> list:
    """What is left to pay or to get back, and whether the file ends where the engine does."""
    parts = paid["TaxesPaid"]
    total = parts["AdvanceTax"] + parts["TDS"] + parts["TCS"] + parts["SelfAssessmentTax"]
    left = liability - total
    return [("Taxes paid", parts["TotalTaxesPaid"], total), ("Tax to pay", paid["BalTaxPayable"], max(0, (left + 5) // 10 * 10)), ("Refund", refund, max(0, (-left + 5) // 10 * 10)),
            ("Total liability", liability, r["total_liability"]), ("Refund against the engine", refund, r["refund"]), ("Tax to pay against the engine", paid["BalTaxPayable"], r["tax_payable"])]


def claimed(usr: dict, got: dict, most: int) -> list:
    """Rule 17: what is allowed is the sum of the parts, but not more than the income it can come off."""
    def amounts(x: dict) -> int:
        return sum(v for k, v in x.items() if (k.startswith("Section80") or k == "AnyOthSec80CCH") and isinstance(v, int))
    more = [k for k, v in got.items() if k != "TotalChapVIADeductions" and isinstance(v, int) and v > at(usr, k)]
    return [("Deductions claimed", usr["TotalChapVIADeductions"], amounts(usr)), ("Deductions allowed", got["TotalChapVIADeductions"], min(max(0, most), amounts(got))), ("Deductions allowed above those claimed", len(more), 0)]


def homes_add_up(homes: list) -> list:
    out = []
    for x in homes:
        n, h = f"House {x['HPSNo']}", x["Rentdetails"]
        out += [(f"{n}: rent left", h["BalanceALV"], max(0, h["AnnualLetableValue"] - h["TotalUnrealizedAndTax"])), (f"{n}: interest", h["IntOnBorwCap"], at(h, "Section24B.TotalInterestUs24B")),
                (f"{n}: loans", at(h, "Section24B.TotalInterestUs24B"), added(listed(h, "Section24B.Section24BDtls"), "InterestUs24B")),
                (f"{n}: income", h["IncomeOfHP"], h["AnnualOfPropOwned"] - h["TotalDeduct"] + h["ArrearsUnrealizedRentRcvd"]),
                (f"{n}: shares", 100, round(x["AsseseeShareProperty"] + added(listed(x, "CoOwners"), "PercentShareProperty")))]
    return out


def schedules_add_up(f: dict, usr: dict, got: dict) -> list:
    """Each deduction against the schedule that explains it."""
    out = [("80C payments", added(listed(f, "Schedule80C.Schedule80CDtls"), "Amount"), at(usr, "Section80C")), ("80D", at(f, "Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn"), at(got, "Section80D")),
           ("80G", at(f, "Schedule80G.TotalEligibleDonationsUs80G"), at(usr, "Section80G")), ("80DD", at(f, "Schedule80DD.DeductionAmount"), at(usr, "Section80DD")), ("80U", at(f, "Schedule80U.DeductionAmount"), at(usr, "Section80U")),
           ("80GGA", at(f, "Schedule80GGA.TotalEligibleDonationAmt80GGA"), at(usr, "Section80GGA")), ("80GGC", at(f, "Schedule80GGC.TotalDonationsUs80GGC"), at(usr, "Section80GGC")),
           ("80GGC allowed", max(at(got, "Section80GGC") or 0, at(f, "Schedule80GGC.TotalEligibleDonationAmt80GGC") or 0), at(f, "Schedule80GGC.TotalEligibleDonationAmt80GGC"))]
    for name in ("80E", "80EE", "80EEA", "80EEB"):
        out.append((name, added(listed(f, f"Schedule{name}.Schedule{name}Dtls"), f"Interest{name}"), at(usr, f"Section{name}")))
    d = at(f, "Schedule80D.Sec80DSelfFamSrCtznHealth") or {}
    for head, parts in (("SelfAndFamily", ("HealthInsPremSlfFam", "PrevHlthChckUpSlfFam")), ("SelfAndFamilySeniorCitizen", ("HlthInsPremSlfFamSrCtzn", "PrevHlthChckUpSlfFamSrCtzn", "MedicalExpSlfFamSrCtzn")),
                        ("Parents", ("HlthInsPremParents", "PrevHlthChckUpParents")), ("ParentsSeniorCitizen", ("HlthInsPremParentsSrCtzn", "PrevHlthChckUpParentsSrCtzn", "MedicalExpParentsSrCtzn"))):
        if head in d:
            cap = 50000 if "Senior" in head else 25000
            out.append((f"80D, {head}", d[head], min(cap, sum(at(d, p) for p in parts))))
    return out
