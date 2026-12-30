"""House property, one block for each house. The case holds the taxpayer's own share; the format wants the whole rent and the share."""
from prosperr.common import RULES, pct
from prosperr.models import CommonFacts

from .needs import Needs
from .portal import Portal

GROUP = "House property"
YES_NO = {"YES": "Yes", "NO": "No"}


def houses(n: Needs, p: Portal, t: CommonFacts, old: bool, at: str) -> list[dict]:
    allowed, repairs = RULES["house_property"]["self_occupied_interest_cap"] if old else 0, RULES["house_property"]["self_occupied_interest_cap_repairs_or_old_loan"]
    hints = p.last_houses if len(p.last_houses) == len(t.house_properties) else [{}] * len(t.house_properties)
    out = []
    for i, (h, hint) in enumerate(zip(t.house_properties, hints)):
        own = h.kind == "self_occupied"
        interest = h.loan_interest
        if own:  # the limit is for all self-occupied houses together
            interest = min(interest, allowed, repairs if h.repairs_or_pre_1999_loan else allowed)
            allowed -= interest
            repairs -= interest if h.repairs_or_pre_1999_loan else 0
        out.append(_house(n, i, h, interest, hint, own, at))
    return out


def _house(n: Needs, i: int, h, interest: int, hint: dict, own: bool, at: str) -> dict:
    def ask(key: str, label: str, place: str = "", hint=None, **more):
        return n.ask(f"house.{i}.{key}", f"House {i + 1}: {label}", f"{at}.{place}" if place else "", hint=hint, group=GROUP, **more)
    where = hint.get("addressDetailWithZipCode") or {}
    shared = ask("shared", "is it owned with someone else?", choices=YES_NO, hint=hint.get("propCoOwnedFlg"))
    share, others = 100, None
    if shared == "YES":
        share = ask("share", "your share, per cent", "AsseseeShareProperty", hint.get("asseseeShareProperty"))
        others = [{"CoOwnersSNo": 1, "NameCoOwner": ask("co_name", "name of the other owner", "CoOwners.NameCoOwner"), "PAN_CoOwner": ask("co_pan", "PAN of the other owner", "CoOwners.PAN_CoOwner"),
                   "PercentShareProperty": None if share is None else round(100 - share, 2)}]
        if share is not None and not 0 < share < 100:
            n.case.append(f"House {i + 1}: a shared house needs a share above 0 and below 100 per cent")
    rent = _rent(n, i, h, interest, share or 100)
    if interest:
        rent["Section24B"] = {"Section24BDtls": loans(n, f"house.{i}.loan", f"House {i + 1}: home loan", interest, f"{at}.Rentdetails.Section24B.Section24BDtls", "InterestUs24B", GROUP,
                                                      ((hint.get("rentdetails") or {}).get("section24B") or {}).get("section24BDtls") or []), "TotalInterestUs24B": interest}
    return {"HPSNo": i + 1,
            "AddressDetailWithZipCode": {"AddrDetail": ask("address", "address", "AddressDetailWithZipCode.AddrDetail", where.get("addrDetail")),
                                         "CityOrTownOrDistrict": ask("city", "city or district", "AddressDetailWithZipCode.CityOrTownOrDistrict", where.get("cityOrTownOrDistrict")),
                                         "StateCode": ask("state", "state", "AddressDetailWithZipCode.StateCode", where.get("stateCode")), "CountryCode": "91",
                                         "PinCode": ask("pin", "PIN code", "AddressDetailWithZipCode.PinCode", where.get("pinCode"))},
            "PropertyOwner": "SE", "PropCoOwnedFlg": shared, "AsseseeShareProperty": share, "CoOwners": others, "ifLetOut": "S" if own else ask("let", "let out, or only counted as let out?", choices={"L": "Let out", "D": "Deemed let out"}),
            "TenantDetails": [{"TenantSNo": 1, "NameofTenant": ask("tenant", "name of the tenant", "TenantDetails.NameofTenant")}] if not own and n.typed.get(f"house.{i}.let") == "L" else None, "Rentdetails": rent}


def _rent(n: Needs, i: int, h, interest: int, share: float) -> dict:
    whole = {name: round(getattr(h, name) * 100 / share) for name in ("annual_rent", "unrealised_rent", "municipal_taxes_paid")}
    left = max(0, whole["annual_rent"] - whole["unrealised_rent"] - whole["municipal_taxes_paid"])
    own = max(0, h.annual_rent - h.unrealised_rent - h.municipal_taxes_paid)
    if abs(left * share / 100 - own) > 1:
        n.cannot.append(f"House {i + 1}: the taxpayer's share of the rent does not work out to whole rupees")
    rate = RULES["house_property"]["standard_deduction_percent"]
    third, arrears = pct(own, rate), h.arrears_of_rent_received - pct(h.arrears_of_rent_received, rate)
    return {"AnnualLetableValue": whole["annual_rent"], "RentNotRealized": whole["unrealised_rent"], "LocalTaxes": whole["municipal_taxes_paid"], "TotalUnrealizedAndTax": whole["unrealised_rent"] + whole["municipal_taxes_paid"],
            "BalanceALV": left, "AnnualOfPropOwned": own, "ThirtyPercentOfBalance": third, "IntOnBorwCap": interest, "TotalDeduct": third + interest, "ArrearsUnrealizedRentRcvd": arrears,
            "IncomeOfHP": own - third - interest + arrears}


def loans(n: Needs, key: str, label: str, interest: int, at: str, name: str, group: str, hints: list[dict] = (), extra: dict[str, str] | None = None) -> list[dict]:
    """Rows of the loans behind an interest deduction. `extra` is what one section asks besides, such as the vehicle's number."""
    out = []
    for i, (row, amount) in enumerate(n.rows(key, label, interest, group)):
        hint = hints[i] if i < len(hints) else {}

        def ask(field: str, text: str, place: str, old: str = "", row=row, hint=hint):
            return n.ask(f"{row}.{field}", f"{label}: {text}", f"{at}.{place}", hint=hint.get(old), group=group)
        out.append({"LoanTknFrom": ask("from", "taken from", "LoanTknFrom", "loanTknFrom"), "BankOrInstnName": ask("lender", "name of the lender", "BankOrInstnName", "bankOrInstnName"),
                    "LoanAccNoOfBankOrInstnRefNo": ask("number", "loan account number", "LoanAccNoOfBankOrInstnRefNo", "loanAccNoOfBankOrInstnRefNo"), "DateofLoan": ask("date", "date of the loan", "DateofLoan", "dateofLoan"),
                    "TotalLoanAmt": ask("total", "loan amount", "TotalLoanAmt", "totalLoanAmt"), "LoanOutstndngAmt": ask("left", "amount still owed on 31 March 2026", "LoanOutstndngAmt"),
                    **{place: ask(place, text, place) for place, text in (extra or {}).items()}, name: amount})
    return out
