"""What ITR-2 asks for without any effect on the tax: directorships, unlisted shares, exempt income, and assets above Rs 1 crore of income."""
from prosperr.common import RULES
from prosperr.itr2.models import Itr2Taxpayer

from .exempt import GROUP as EXEMPT
from .exempt import exempt_income
from .needs import Needs

LAND_DETAILS_ABOVE = 500000  # farm income, from which Schedule EI asks for each piece of land
COMPANIES, ASSETS = "Companies", "Assets and liabilities on 31 March 2026"
OWNED = {"DepositsInBank": "bank deposits and balances", "SharesAndSecurities": "shares and securities", "InsurancePolicies": "insurance policies", "LoansAndAdvancesGiven": "loans given", "CashInHand": "cash in hand",
         "JewelleryBullionEtc": "jewellery and bullion", "ArchCollDrawPaintSulpArt": "art and collections", "VehiclYachtsBoatsAircrafts": "vehicles, boats and aircraft"}


def _told(n: Needs, t: Itr2Taxpayer, name: str, question: str) -> str | None:
    """A "No" goes into the return only if somebody said so: a case that is silent gets the question."""
    if name in t.disclosures.model_fields_set:
        return "Y" if getattr(t.disclosures, name) else "N"
    return n.ask(f"told.{name}", question, group=COMPANIES if name != "has_foreign_assets" else "Foreign assets", choices={"N": "No", "Y": "Yes"})


def foreign_assets(n: Needs, t: Itr2Taxpayer) -> str | None:
    answer = _told(n, t, "has_foreign_assets", "Any asset, bank account, employer shares or signing authority abroad in the calendar year 2025?")
    if answer == "Y":
        n.cannot.append("Foreign assets (Schedule FA)")
    return {"Y": "YES", "N": "NO", None: None}[answer]


def director_and_shares(n: Needs, t: Itr2Taxpayer) -> dict:
    at = "PartA_GEN1.FilingStatus"
    out = {"CompDirectorPrvYrFlg": _told(n, t, "director_in_company", "Director in a company at any time in the year?"), "HeldUnlistedEqShrPrYrFlg": _told(n, t, "held_unlisted_shares", "Held unlisted shares at any time in the year?")}

    def rows(key: str, label: str, place: str, fields: tuple) -> list[dict]:
        return [{name: n.ask(f"{key}.{i}.{name}", f"{label} {i + 1}: {words}", f"{at}.{place}.{name}", group=COMPANIES, optional=not needed) for name, words, needed in fields}
                for i in range(n.count(f"{key}.count", f"{label}: how many?", COMPANIES, 1, 1))]
    company = (("NameOfCompany", "name", True), ("CompanyType", "Indian or foreign?", True), ("PAN", "PAN", False))
    if out["CompDirectorPrvYrFlg"] == "Y":
        out["CompDirectorPrvYr"] = {"CompDirectorPrvYrDtls": rows("director", "Company as director", "CompDirectorPrvYr.CompDirectorPrvYrDtls", (*company, ("SharesTypes", "are its shares listed?", True), ("DIN", "your director number (DIN)", False)))}
    if out["HeldUnlistedEqShrPrYrFlg"] == "Y":
        out["HeldUnlistedEqShrPrYr"] = {"HeldUnlistedEqShrPrYrDtls": rows("unlisted", "Unlisted company", "HeldUnlistedEqShrPrYr.HeldUnlistedEqShrPrYrDtls", (
            *company, ("OpngBalNumberOfShares", "shares held on 1 April 2025", True), ("OpngBalCostOfAcquisition", "their cost", True), ("ShrAcqDurYrNumberOfShares", "shares bought in the year", False), ("DateOfSubscrPurchase", "date they were bought", False),
            ("FaceValuePerShare", "face value of each", False), ("IssuePricePerShare", "issue price of each", False), ("PurchasePricePerShare", "purchase price of each", False), ("ShrTrnfNumberOfShares", "shares sold in the year", False),
            ("ShrTrnfSaleConsideration", "price they were sold for", False), ("ClsngBalNumberOfShares", "shares held on 31 March 2026", True), ("ClsngBalCostOfAcquisition", "their cost", True)))}
    return out


def exempt(n: Needs, t: Itr2Taxpayer) -> dict | None:
    rows, farm = exempt_income(n, "ScheduleEI.OthersInc.OthersIncDtls"), t.agricultural_income
    others = sum(x["OthAmount"] or 0 for x in rows)
    if not rows and not farm:
        return None
    out = {**n.form.empty("ScheduleEI"), "OthersInc": {"OthersIncDtls": rows}, "Others": others, "TotalExemptInc": others + farm}
    if farm:
        gross = n.ask("farm.gross", f"Farm income of Rs {farm}: receipts before expenses", "ScheduleEI.GrossAgriRecpt", group=EXEMPT)
        if gross is not None and gross < farm:
            n.case.append("Farm receipts are less than the net farm income in the case")
        out |= {"NetAgriIncOrOthrIncRule7": farm, "GrossAgriRecpt": gross, "ExpIncAgri": None if gross is None else gross - farm}
    if farm > LAND_DETAILS_ABOVE:
        at = "ScheduleEI.ExcNetAgriInc.ExcNetAgriIncDtls"
        out["ExcNetAgriInc"] = {"ExcNetAgriIncDtls": [{name: n.ask(f"farm.{i}.{name}", f"Farm land {i + 1}: {words}", f"{at}.{name}", group=EXEMPT) for name, words in (
            ("NameOfDistrict", "district"), ("PinCode", "PIN code"), ("MeasurementOfLand", "size in acres"), ("AgriLandOwnedFlag", "owned or held on lease?"), ("AgriLandIrrigatedFlag", "irrigated or rain-fed?"))}
            for i in range(n.count("farm.count", "Pieces of farm land: how many?", EXEMPT, 1, 1))]}
    return out


def assets(n: Needs, total_income: int) -> dict | None:
    if total_income <= RULES["assets_disclosed_above"]:
        return None

    def ask(key: str, label: str, place: str):
        return n.ask(f"assets.{key}", label, f"ScheduleAL.{place}", group=ASSETS)
    homes = []
    for i in range(n.count("assets.homes", "Land and buildings owned: how many? Enter 0 if none", ASSETS)):
        def at(key: str, label: str, place: str, i=i):
            return ask(f"home.{i}.{key}", f"Land or building {i + 1}: {label}", f"ImmovableDetails.{place}")
        homes.append({"Description": at("what", "what it is, in a few words", "Description"), "Amount": at("cost", "cost", "Amount"),
                      "AddressAL": {"ResidenceNo": at("house", "flat, house or plot number", "AddressAL.ResidenceNo"), "LocalityOrArea": at("area", "area", "AddressAL.LocalityOrArea"), "CityOrTownOrDistrict": at("city", "city or district", "AddressAL.CityOrTownOrDistrict"),
                                    "StateCode": at("state", "state", "AddressAL.StateCode"), "CountryCode": at("country", "country", "AddressAL.CountryCode"), "PinCode": at("pin", "PIN code", "AddressAL.PinCode")}})
    return {"ImmovableDetails": homes, "MovableAsset": {place: ask(place, f"Cost of {words} (0 if none)", f"MovableAsset.{place}") for place, words in OWNED.items()},
            "LiabilityInRelatAssets": ask("debts", "Loans and debts taken for all these assets (0 if none)", "LiabilityInRelatAssets")}
