import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
r1 = subprocess.run([sys.executable, str(ROOT / "context_diet.py"), "scan", str(ROOT)], capture_output=True, text=True)
assert r1.returncode == 0, r1.stdout + r1.stderr
d1 = json.loads(r1.stdout)
assert d1["total_files"] >= 5 and d1["total_est_tokens"] > 0
r2 = subprocess.run([sys.executable, str(ROOT / "context_diet.py"), "suggest-ignore", str(ROOT)], capture_output=True, text=True)
assert r2.returncode == 0
print("context-diet smoke ok (2 tests)")
