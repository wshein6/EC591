"""Weekly refresh: run every fetch script; a failure in one does not stop the others."""
import subprocess
import sys

STEPS = ["pipeline.fetch_live_snapshot", "pipeline.fetch_hdr", "pipeline.fetch_tiva"]

rc = 0
for s in STEPS:
    print(f"== {s}")
    r = subprocess.run([sys.executable, "-m", s])
    rc |= r.returncode
sys.exit(0)  # partial refreshes are fine: the app falls back to the last saved copy
