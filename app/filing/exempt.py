"""Exempt income. The case holds none but that from farming, so the user is asked for the rest."""
from .needs import Needs

GROUP = "Exempt income"


def exempt_income(n: Needs, at: str) -> list[dict]:
    rows = []
    for i in range(n.count("exempt.count", "Exempt income to report, such as PPF interest: how many kinds? Enter 0 if none", GROUP)):
        def ask(key: str, label: str, place: str, i=i):
            return n.ask(f"exempt.{i}.{key}", f"Exempt income {i + 1}: {label}", f"{at}.{place}", group=GROUP)
        rows.append({"Category": ask("category", "group", "Category"), "SubCategory": ask("kind", "section", "SubCategory"), "OthAmount": ask("amount", "amount", "OthAmount")})
    return rows
