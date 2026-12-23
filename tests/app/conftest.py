"""Every test run gets its own database, never the real one."""
import os
import tempfile

os.environ["PROSPERR_DATA"] = tempfile.mkdtemp(prefix="prosperr-test-")
os.environ.pop("DATABASE_URL", None)
