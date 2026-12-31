"""The yes/no questions that decide the ITR form. Documents can hint at an answer but never give it: silence is not a no."""
from collections.abc import Collection
from typing import NamedTuple


class Question(NamedTuple):
    id: str
    ask: str
    help: str = ""
    kind: str = "yesno"  # yesno, amount, date, choice
    choices: tuple[tuple[str, str], ...] = ()
    only_if: tuple[str, object] | None = None  # another question's id and answer, or a tuple of answers
    needs_hint: bool = False  # asked only when a document points to it


QUESTIONS = [
    Question("date_of_birth", "Date of birth?", "Age changes the tax slabs", "date"),
    Question("filing_date", "When was the return filed, or when will it be?", "For a filed return, use the date on its acknowledgement", "date"),
    Question("residence", "Where did you live in this and recent years?", "Resident means mostly in India, this year and before", "choice",
             (("resident", "India, as usual"), ("not_ordinarily_resident", "Came back recently (RNOR)"), ("non_resident", "Abroad (NRI)"))),
    Question("business", "Any business, freelance or professional income, or a share in a partnership firm?", "Includes consulting, tuition, commission and online sales"),
    Question("fno", "Any trading in futures and options, or intraday trading?", "The tax law treats both as business"),
    Question("presumptive", "Was the profit declared as a fixed share of the receipts, without keeping books?",
             "Say yes if ITR-4 was or will be filed. It means at least half of professional fees (44ADA), 6% or 8% of business sales (44AD), or a fixed sum per goods vehicle (44AE)", only_if=("business", True)),
    Question("other_business", "Any other business income besides that?", "A share, interest or pay from a partnership firm, or a business with its actual profit", only_if=("presumptive", True)),
    Question("sold", "Any shares, mutual funds, property, gold or bonds sold?", "{year}", "choice",
             (("none", "Nothing sold"), ("only_112a", "Only shares or equity funds held over a year, with no loss"), ("other", "Something else, or a loss"))),
    Question("more_sales", "Were any shares or funds sold that the AIS doesn't list?",
             "The AIS can miss whole sales, for example from a second demat account or a fund house. Compare it with the capital gains statement of every broker and fund house", "choice",
             (("no", "No, the AIS has every sale"), ("missing", "Yes, and I still have to add them"), ("added", "Yes, and I have added them")), ("sold", ("only_112a", "other")), True),
    Question("gain_112a", "Total gain on those shares and equity funds?", "Up to ₹1,25,000 is tax free", "amount", only_if=("sold", "only_112a")),
    Question("crypto", "Any crypto or NFT sold or swapped?"),
    Question("foreign", "Any asset, bank account, employer shares or income abroad?", "Includes foreign stocks held through an app, and signing authority in an account"),
    Question("director", "Director of any company?"),
    Question("unlisted", "Held shares of a company that is not on the stock exchange?", "Includes startup shares and exercised ESOPs"),
    Question("many_houses", "Own more than two houses or flats?"),
    Question("losses", "Any loss brought forward from an earlier year, or a loss this year?", "Schedule CFL of last year's return shows it"),
    Question("farm", "Income from farming?", "Exempt, but above ₹5,000 it changes the form. Enter 0 if none", "amount"),
    Question("special", "Any lottery, betting, game show or online game winnings?"),
    Question("rare", "Any of these: income shared under the Goa civil code, a retirement account abroad, TDS on cash withdrawals, start-up shares with tax put off, or income on which tax was deducted in another person's name?"),
]
BY_ID = {q.id: q for q in QUESTIONS}


def asked(answers: dict, hints: Collection[str] = ()) -> list[Question]:
    """Those that apply, given the answers so far and the questions that the documents have a hint for."""
    return [q for q in QUESTIONS if _applies(q, answers) and (not q.needs_hint or q.id in hints)]


def _applies(q: Question, answers: dict) -> bool:
    if q.only_if is None:
        return True
    other, wanted = q.only_if
    return answers.get(other) in (wanted if isinstance(wanted, tuple) else (wanted,))


def unanswered(answers: dict, hints: Collection[str] = ()) -> list[str]:
    return [q.id for q in asked(answers, hints) if q.id not in answers]


def sales_missing(answers: dict, hints: Collection[str] = ()) -> bool:
    """The user said that sales are still to be added, so the tax cannot be final."""
    return answers.get("more_sales") == "missing" and "more_sales" in [q.id for q in asked(answers, hints)]
