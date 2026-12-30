"""Income on a presumptive basis: s.44AD, 44ADA and 44AE, and s.44B to 44BBD for non-residents."""
from fractions import Fraction
from typing import Literal, NamedTuple

from ..basis import rupees
from ..common import RULES
from .presumptive_models import GoodsCarriage, NonResidentBusiness, PartnersPay, Presumptive

Who = Literal["individual", "huf", "firm"]


class PresumptiveIncome(NamedTuple):
    business: int  # s.44AD
    profession: int  # s.44ADA
    goods_carriages: int  # s.44AE, after a firm's payments to partners
    non_resident: int = 0

    @property
    def total(self) -> int:
        return sum(self)

    @property
    def due_in_march(self) -> int:
        """s.211(1)(b) and 234C(1)(b): with income u/s 44AD or 44ADA, all advance tax is due once, by 15 March. s.44AE is not in them."""
        return self.business + self.profession


def _little_cash(cash: int, total: int) -> bool:
    return cash * 100 <= total * RULES["presumptive"]["little_cash_percent"]


def _limit(rules: dict, name: str, cash: int, total: int) -> int:
    return rules[f"{name}_limit_little_cash" if _little_cash(cash, total) else f"{name}_limit"]


def within_limit_44ad(turnover: int, cash: int) -> bool:
    return turnover <= _limit(RULES["presumptive"]["business"], "turnover", cash, turnover)


def within_limit_44ada(receipts: int, cash: int) -> bool:
    return receipts <= _limit(RULES["presumptive"]["profession"], "receipts", cash, receipts)


def least_profit_44ad(turnover: int, through_bank: int):
    r = RULES["presumptive"]["business"]
    return rupees(Fraction(through_bank * r["percent_through_bank"] + (turnover - through_bank) * r["percent"], 100))


def least_profit_44ada(receipts: int):
    return rupees(Fraction(receipts * RULES["presumptive"]["profession"]["percent"], 100))


def least_profit_44ae(v: GoodsCarriage):
    r = RULES["presumptive"]["goods_carriages"]
    if v.gross_weight_kg > r["heavy_above_kg"]:
        return rupees(Fraction(v.gross_weight_kg, 1000) * r["per_ton_month"] * v.months_owned)
    return r["per_month"] * v.months_owned


def presumptive_issues(p: Presumptive, who: Who, resident: bool, claims_part_c: bool = False) -> list[str]:
    """Why presumptive income cannot be used as given."""
    turnover, cash = sum(b.turnover for b in p.businesses), sum(b.received_in_cash for b in p.businesses)
    receipts, fees_in_cash = sum(x.receipts for x in p.professions), sum(x.received_in_cash for x in p.professions)
    ad, ada, ae = bool(p.businesses), bool(p.professions), bool(p.goods_carriages)
    most, books = RULES["presumptive"]["goods_carriages"]["most_vehicles"], "Work the profit out from the books (ITR-3)"
    checks = [
        ((ad or ada) and not resident, "Presumptive income u/s 44AD and 44ADA is for residents only. " + books),
        (ada and who == "huf", "A Hindu undivided family cannot use s.44ADA. " + books),
        (ad and not within_limit_44ad(turnover, cash), "Turnover is above the limit of s.44AD: Rs 2 crore, or Rs 3 crore if not more than 5% was received in cash. "
         "The accounts must be audited. " + books),
        (ada and not within_limit_44ada(receipts, fees_in_cash), "Receipts are above the limit of s.44ADA: Rs 50 lakh, or Rs 75 lakh if not more than 5% was received in cash. "
         "The accounts must be audited. " + books),
        (ad and p.barred_from_44ad, "s.44AD cannot be used for five years after leaving it (s.44AD(4)). " + books),
        (ad and ada, "s.44AD is not open to a person who also carries on a profession of s.44AA(1) (s.44AD(6)): the business needs its profit from the books (ITR-3)"),
        (ad and p.earns_commission_or_brokerage, "s.44AD is not open to a person who earns commission or brokerage (s.44AD(6)). " + books),
        (ad and p.runs_an_agency, "s.44AD is not open to a person who runs an agency business (s.44AD(6)). " + books),
        (ad and claims_part_c, "s.44AD is not open to a person who claims a deduction u/s 10AA or 80-IA to 80RRB, royalty on books and patents included. Leave the deduction out, or: " + books),
        (ae and len(p.goods_carriages) > most and p.most_carriages_at_a_time is None,
         "More than ten goods carriages are listed: give most_carriages_at_a_time, the most that were owned on any one day"),
        (ae and (p.most_carriages_at_a_time or 0) > most, "s.44AE is only for an owner of up to ten goods carriages at any time. " + books),
        (ae and sum(v.months_owned == 12 for v in p.goods_carriages) > most, "More than ten goods carriages were owned all year. s.44AE is for up to ten. " + books),
        (who != "firm" and p.partners_pay != PartnersPay(), "Only a firm pays partners: leave out partners_pay"),
    ]
    return [message for failed, message in checks if failed]


def _allowed_partners_pay(income, pay: PartnersPay, warnings: list):
    """s.44AE(3) proviso with s.40(b): interest up to 12%, and pay up to a share of the book profit left after it."""
    r = RULES["partners_pay"]
    interest = rupees(pay.interest * min(Fraction(1), Fraction(r["interest_percent"]) / Fraction(str(pay.interest_rate_percent))))
    book_profit = income - interest
    first = min(max(0, book_profit), r["first_slab"])
    most = max(Fraction(r["least"]), Fraction(first * r["first_slab_percent"]) / 100) + Fraction(max(0, book_profit - r["first_slab"]) * r["balance_percent"]) / 100
    allowed = interest + min(pay.pay_of_working_partners, rupees(most))
    if allowed < pay.interest + pay.pay_of_working_partners:
        warnings.append("Interest above 12% a year and partners' pay above the limit of s.40(b) were not deducted")
    if allowed > income:
        warnings.append("Payments to partners are more than the income from goods carriages: the loss cannot be shown in ITR-4 (s.44AE), so only the income was used up")
    return min(allowed, income)


def presumptive_income(p: Presumptive, who: Who, warnings: list, non_resident: list[NonResidentBusiness] = ()) -> PresumptiveIncome:
    """The higher of the presumptive and the declared profit for each business, profession and vehicle."""
    def higher(least, declared: int | None, what: str):
        if declared is not None and declared < least:
            warnings.append(f"{what}: Rs {declared} is less than the presumptive profit, which was used. To declare less, the profit must come from the books (ITR-3)")
        return max(least, declared or 0)
    business = sum(higher(least_profit_44ad(b.turnover, b.received_through_bank), b.declared_profit, b.name) for b in p.businesses)
    profession = sum(higher(least_profit_44ada(x.receipts), x.declared_profit, x.name) for x in p.professions)
    carriages = sum(higher(least_profit_44ae(v), v.declared_profit, "Goods carriage") for v in p.goods_carriages)
    if who == "firm" and carriages:
        carriages -= _allowed_partners_pay(carriages, p.partners_pay, warnings)
    percent = RULES["presumptive"]["non_resident_percent"]
    abroad = sum(rupees(x.receipts * Fraction(str(percent[x.kind])) / 100) for x in non_resident)
    return PresumptiveIncome(business, profession, carriages, abroad)
