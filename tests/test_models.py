import unittest
import numpy as np
import pandas as pd
from src.models import fit_linear_regression, regression_metrics, route_priority_score

class TestModels(unittest.TestCase):
    def test_linear_regression(self):
        model = fit_linear_regression([1,2,3,4], [3,5,7,9])
        self.assertAlmostEqual(model["slope"], 2.0, places=6)
        self.assertAlmostEqual(model["intercept"], 1.0, places=6)

    def test_metrics(self):
        metrics = regression_metrics([1,2,3], [1,2,4])
        self.assertGreater(metrics["mae"], 0)
        self.assertGreater(metrics["rmse"], 0)

    def test_priority(self):
        df = pd.DataFrame({
            "route":["A","A","B","B"],
            "annual_passengers_m":[1,2,3,4],
            "annual_revenue_usd_m":[10,20,30,40],
        })
        result = route_priority_score(df)
        self.assertEqual(result.index[0], "B")
        self.assertTrue(result["score_priorite"].between(0,100).all())

if __name__ == "__main__":
    unittest.main()
