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
