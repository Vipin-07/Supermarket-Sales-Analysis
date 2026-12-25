"""Regenerate the complete project, from the repository or any working directory."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Run the synthetic supermarket analysis.")
parser.add_argument("--regenerate-data", action="store_true", help="Regenerate the synthetic raw dataset with seed 42.")
args = parser.parse_args()
scripts = ["eda_analysis.py", "ai_insights.py", "build_notebook.py", "build_report.py"]
if args.regenerate_data or not (ROOT / "data/supermarket_sales.csv").exists():
    scripts.insert(0, "generate_data.py")
for script in scripts:
    print(f"Running {script}", flush=True)
    subprocess.run([sys.executable, str(ROOT / "src" / script)], cwd=ROOT, check=True)
print("Finished. See outputs/, notebooks/, and report/.")
