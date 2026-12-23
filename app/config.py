"""Where things are. Each can be changed with an environment variable."""
import os
import secrets
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = Path(os.environ.get("PROSPERR_DATA", ROOT / "data"))
DATABASE_URL = os.environ.get("DATABASE_URL", f"sqlite:///{DATA / 'prosperr.db'}")

ASSESSMENT_YEAR, FINANCIAL_YEAR = "2026-27", "2025-26"
MAX_FILE_BYTES = 25 * 1024 * 1024


def secret() -> bytes:
    """Key for the PAN fingerprints. It is kept outside the database, so the database alone cannot reveal a PAN."""
    path = DATA / "secret.key"
    if not path.exists():
        DATA.mkdir(parents=True, exist_ok=True)
        path.write_bytes(secrets.token_bytes(32))
        path.chmod(0o600)
    return path.read_bytes()


def setting(name: str) -> str:
    """From the environment, or a NAME=value line in data/settings.env. Read each time, so a change needs no restart."""
    if name in os.environ:
        return os.environ[name].strip()
    path = DATA / "settings.env"
    lines = path.read_text().splitlines() if path.exists() else []
    found = [line.split("=", 1)[1] for line in lines if "=" in line and line.split("=", 1)[0].strip() == name]
    return found[-1].strip().strip("\"'") if found else ""


def computer() -> str:
    """A random id for this computer, to tell its logs from another's. It says nothing about the computer or its owner."""
    path = DATA / "computer.id"
    if not path.exists():
        DATA.mkdir(parents=True, exist_ok=True)
        path.write_text(secrets.token_hex(4))
    return path.read_text().strip()
