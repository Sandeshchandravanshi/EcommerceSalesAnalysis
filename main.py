# ============================================================
# main.py
# Kaam: Yeh ek hi file run karo — pura project chal jaayega
#       clean → load → visualize sab automatically hoga
# ============================================================

import subprocess
import sys
import os

print("=" * 55)
print("  AMAZON SALES ANALYSIS — PROJECT START")
print("=" * 55)

scripts = [
    ("scripts/clean_data.py",  "Step 1: Data Cleaning"),
    ("scripts/load_data.py",   "Step 2: Database Load + SQL Analysis"),
    ("scripts/visualize.py",   "Step 3: Charts Generate"),
]

for path, label in scripts:
    print(f"\n\n{'#'*55}")
    print(f"  {label}")
    print(f"{'#'*55}\n")
    result = subprocess.run([sys.executable, path], capture_output=False)
    if result.returncode != 0:
        print(f"\n❌ Error in {path}. Baaki steps rok diye.")
        sys.exit(1)

print("\n" + "="*55)
print("  ✅ PROJECT COMPLETE!")
print("  Charts folder mein jaake charts dekho")
print("="*55)