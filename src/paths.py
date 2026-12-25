"""Repository paths used by the reproducible analysis scripts."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "outputs"
CHARTS = OUTPUTS / "charts"
NOTEBOOKS = ROOT / "notebooks"
REPORT = ROOT / "report"
for directory in (DATA, OUTPUTS, CHARTS, NOTEBOOKS, REPORT):
    directory.mkdir(parents=True, exist_ok=True)
