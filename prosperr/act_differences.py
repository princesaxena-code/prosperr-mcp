"""Warnings where the Act, read word by word, gives another figure than the department's utility or portal.

The portal works these figures out itself, so the result keeps its figure and the user is told what the Act could give.
rule_checker/FINDINGS.md has the passages."""
from .common import RULES


def warn_rebate(ours: int, by_the_act: int, warnings: list) -> None:
    """Both figures are tax with surcharge and cess. s.87A counts total income for the Rs 12 lakh limit; the utilities leave out income at special rates."""
    if by_the_act > ours:
        warnings.append(f"Rebate u/s 87A, new regime: tax with cess is Rs {ours} as the department's utility works it out, which looks only at income taxed at slab rates for the "
                        f"Rs 12 lakh limit. By the words of the Act, which count total income, it could be Rs {by_the_act}. The department could ask for "
                        f"the difference of Rs {by_the_act - ours} later: check with a tax professional")


def warn_minimum_tax_credit(used: int, by_the_act: int, warnings: list) -> None:
    """s.115JD(5), 115JEE(3) and 115JF(b)."""
    if by_the_act < used:
        warnings.append(f"Minimum tax credit, old regime: Rs {used} is used, as in the department's utility. The Act allows it only up to normal tax less minimum tax (s.115JD(5)), "
                        f"even if no royalty deduction is claimed this year: that is Rs {by_the_act}. The department could ask for the difference "
                        f"of Rs {used - by_the_act} later: check with a tax professional before using more")


def warn_family_pension(regime: str, deducted: int, warnings: list) -> None:
    limit = RULES["old"]["family_pension_cap"]
    if regime == "new" and deducted > limit:
        warnings.append(f"Family pension, new regime: Rs {deducted} is deducted, as the portal allows up to Rs {RULES['new']['family_pension_cap']}. By the words of s.57(iia) the limit is "
                        f"Rs {limit} this year, probably a drafting slip in the Act")
