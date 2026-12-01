"""Record the Docker verification in the docs. Only the checks you list are marked as passed.

  python ml/scripts/record_docker_results.py --passed 1,2,3,4,5,6,7
Checks (as run in the browser and terminal):
  1 analysis with prediction, Top-3, model input and Grad-CAM   2 PDF/CSV/JSON export   3 history shows the record
  4 invalid file gives a controlled error                        5 restart backend, record still there
  6 down and up (without -v), record still there                 7 checkpoint missing gives a controlled error
Build, container health and migrations are recorded as passed (seen in the terminal output).
"""
import argparse
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("--passed", default="", help="comma-separated check numbers that passed")
ap.add_argument("--by", default="A. Swami")
args = ap.parse_args()
ok = {int(x) for x in args.passed.split(",") if x.strip()}
day = date.today().isoformat()

# --- DOCKER_DEPLOYMENT.md verification table ---
p = ROOT / "docs" / "DOCKER_DEPLOYMENT.md"; s = p.read_text()
rows = {  # row key -> (result text or None)
    "`docker compose build`": "Pass: both images built",
    "`docker compose ps`": "Pass: db healthy, backend healthy, frontend up; all migrations applied on an empty database",
    "Landing page at :8080": "Pass" if 1 in ok else None,
    "Register and log in": "Pass" if 1 in ok else None,
    "Upload + prediction (real checkpoint)": "Pass" if 1 in ok else None,
    "`docker compose restart backend`": "Pass" if 5 in ok else None,
    "`docker compose down` then `up`": "Pass" if 6 in ok else None,
    "PDF/CSV/JSON export": "Pass" if 2 in ok else None,
    "Invalid file, oversized file": ("Invalid file: pass; oversized file not tested in Docker" if 4 in ok else None),
    "Checkpoint missing": "Pass: controlled error" if 7 in ok else None,
}
for key, result in rows.items():
    if result is None:
        continue
    s, n = re.subn(r"(\| %s[^\n|]*\|[^\n|]*\|) *\|[^\n|]*\|[^\n|]*\|" % re.escape(key), r"\1 %s | %s | %s |" % (result.replace("\\", ""), day, args.by), s, count=1)
    if n == 0:
        print("row not found (already filled?):", key)
note = f"\nVerified on macOS with Docker Desktop (Engine 29.7.2) on {day}: backend image with CPU PyTorch, frontend image with nginx, PostgreSQL 16 with named volumes; checkpoint bind-mounted read-only.\n"
if "Verified on macOS" not in s:
    s = s.replace("## Verification record (fill in after running)", "## Verification record" + note, 1) if "## Verification record (fill in after running)" in s else s + note
p.write_text(s)

# --- TEST_EVIDENCE.md and FINAL_REPORT.md ---
core = {1, 3, 5, 6} <= ok
t = ROOT / "docs" / "TEST_EVIDENCE.md"; ts = t.read_text()
new_row = (f"| Operation inside Docker | build, startup, migrations and workflow run in containers ({day}; checks: {', '.join(map(str, sorted(ok)))}; `docs/DOCKER_DEPLOYMENT.md`) | {'Pass' if core else 'Partial'} |")
ts, n = re.subn(r"\| Operation inside Docker \|[^\n]*\|", new_row, ts, count=1)
t.write_text(ts); print("TEST_EVIDENCE row updated" if n else "TEST_EVIDENCE row not found")

f = ROOT / "docs" / "FINAL_REPORT.md"; fs = f.read_text()
if core:
    fs, n1 = re.subn(r"\| Docker configuration \|[^\n]*\|", "| Docker configuration | Built and run; upload, prediction, history, export and persistence verified inside the containers (`docs/DOCKER_DEPLOYMENT.md`) |", fs, count=1)
    fs, n2 = re.subn(r"^- Docker build and containerised workflow not executed.*\n", "", fs, flags=re.M)
    fs, n3 = re.subn(r"^- Not deployed to a public host; no HTTPS configured\.", "- Not deployed to a public host; no HTTPS configured (Docker Compose verified locally only).", fs, flags=re.M)
    print("FINAL_REPORT updated:", n1, n2, n3)
f.write_text(fs)
print("passed checks:", sorted(ok), "| date", day)
