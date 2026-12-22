"""Line-by-line comparison with Winman."""
from .models import RevisedReturn, Taxpayer, UpdatedReturn
from .original import compute_itr1
from .revised import compute_revised_return
from .updated import compute_updated_return

COMPARABLE = ("hra_exemption", "income_from_salary", "income_from_house_property", "income_from_other_sources", "gross_total_income",
              "total_deductions", "total_income", "tax_at_slab_rates", "rebate_87A", "cess", "relief_89", "net_tax",
              "interest_234A", "interest_234B", "interest_234C", "fee_234F", "total_liability", "tax_payable", "refund")
COMPARABLE_REVISED = COMPARABLE + ("fee_234I",)
COMPARABLE_UPDATED = COMPARABLE[:-3] + ("tax_due", "interest_due", "additional_tax", "total_payable")


def compare_with_winman(t: Taxpayer, regime: str, winman: dict[str, int], revised: RevisedReturn | None = None,
                        updated: UpdatedReturn | None = None) -> dict:
    """Line-by-line difference. Lines missing from `winman` are reported, not assumed equal."""
    if revised and updated:
        raise ValueError("Give revised or updated, not both")
    comparable = COMPARABLE_REVISED if revised else COMPARABLE_UPDATED if updated else COMPARABLE
    unknown = sorted(set(winman) - set(comparable))
    if unknown:
        raise ValueError(f"Unknown lines {unknown}. Allowed: {list(comparable)}")
    if not winman:
        raise ValueError("Give at least one Winman figure to compare")
    result = (compute_revised_return(t, revised) if revised else compute_updated_return(t, updated) if updated
              else compute_itr1(t))
    r = result.get("computation") if updated else result.get(f"{regime}_regime")
    if r is None:
        return {"match": False, "issues": result["issues"]}
    if r["regime"] != regime:
        raise ValueError(f"This updated return must use the {r['regime']} regime")
    issues = result["issues"] or r["issues"]
    ours = {**r, "hra_exemption": r["salary"]["hra_exemption"], "income_from_salary": r["salary"]["income_from_salary"],
            "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
            "total_deductions": r["deductions_chapter_via"]["total_allowed"]}
    differences = [{"line": k, "prosperr": ours.get(k), "winman": winman[k],
                    "difference": None if ours.get(k) is None else ours[k] - winman[k]}
                   for k in comparable if k in winman and ours.get(k) != winman[k]]
    return {"match": not differences and not issues, "regime": regime, "issues": issues,
            "differences": differences, "not_compared": [k for k in comparable if k not in winman]}
