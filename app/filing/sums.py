"""Small helpers to read a finished file by path."""


def at(x: dict, path: str):
    """The value at `path`, or 0 if there is none."""
    for name in path.split("."):
        x = x.get(name) if isinstance(x, dict) else None
        if x is None:
            return 0
    return x


def listed(f: dict, path: str) -> list:
    return at(f, path) or []


def added(rows: list, path: str) -> int:
    return sum(at(x, path) for x in rows or [])


def quarters(f: dict, path: str) -> int:
    return sum((at(f, f"{path}.DateRange") or {}).values())
