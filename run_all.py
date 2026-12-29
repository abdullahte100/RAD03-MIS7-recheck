#!/usr/bin/env python3
"""One-command reproduction; no historical generator or network access."""
import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for name in ("verify_exact.py","check_coverage.py","check_smt.py"):
    subprocess.run([sys.executable,str(root/name)],cwd=root,check=True)
print("REVIEW CHECKS PASSED (not human peer review)")
