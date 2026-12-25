import json
from pathlib import Path
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

class AnalysisTests(unittest.TestCase):
    def test_clean_data(self):
        raw = pd.read_csv(ROOT / "data/supermarket_sales.csv")
        clean = pd.read_csv(ROOT / "data/supermarket_sales_clean.csv")
        self.assertEqual(len(raw), 1002)
        self.assertEqual(len(clean), 1000)
        self.assertTrue(clean.invoice_id.is_unique)
        self.assertFalse(clean.rating.isna().any())
        self.assertTrue(((clean.unit_price * clean.quantity * 1.05 - clean.sales).abs() < 0.011).all())
        self.assertAlmostEqual(clean.sales.sum(), 315081.86, places=2)

    def test_metrics_and_segments(self):
        metrics = json.loads((ROOT / "outputs/metrics.json").read_text())
        segments = pd.read_csv(ROOT / "outputs/transaction_segments.csv")
        self.assertEqual(metrics["test_rows"], 200)
        self.assertLess(metrics["simulation_formula_baseline_mae"], 0.01)
        self.assertEqual(sum(s["count"] for s in metrics["segments"]), 1000)
        self.assertEqual(segments.segment_label.nunique(), 3)
        self.assertTrue(segments.invoice_id.is_unique)

    def test_report_and_notebook(self):
        charts = list((ROOT / "outputs/charts").glob("*.png"))
        self.assertEqual(len(charts), 9)
        for chart in charts:
            self.assertEqual(chart.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
        self.assertTrue((ROOT / "report/Supermarket_Sales_Analysis_Report.pdf").read_bytes().startswith(b"%PDF"))
        notebook = json.loads((ROOT / "notebooks/Supermarket_Sales_Analysis.ipynb").read_text())
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                compile("".join(cell["source"]), "notebook", "exec")

if __name__ == "__main__":
    unittest.main()
