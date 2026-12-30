"""No wearable data needed: synthetic checks for signal-processing helpers."""
from pathlib import Path
import sys
import unittest

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/scripts/helper_f"))
from signal_processing import low_pass_filter, pca


class SignalProcessingTests(unittest.TestCase):
    def test_filter_removes_high_frequency_component(self):
        fs = 100
        t = np.arange(0, 5, 1 / fs)
        expected = np.sin(2 * np.pi * 2 * t)
        observed = expected + 0.6 * np.sin(2 * np.pi * 30 * t)
        for output in ("ba", "sos"):
            got = low_pass_filter(observed, 4, fs, 6, t, output=output).fit().transform()
            self.assertEqual(got.shape, expected.shape)
            self.assertLess(np.sqrt(np.mean((got[30:-30] - expected[30:-30]) ** 2)), 0.03)

    def test_invalid_cutoff(self):
        with self.assertRaisesRegex(ValueError, "Nyquist"):
            low_pass_filter(np.zeros(100), 3, 100, 50, None).fit()

    def test_pca_preserves_index_and_reuses_fit(self):
        df = pd.DataFrame({"x": [0, 1, 2, 3, 4], "y": [0, 2, 4, 6, 8]},
                          index=[10, 20, 30, 40, 50])
        model = pca(df.iloc[:4], ["x", "y"], 1).fit()
        self.assertEqual(list(model.pc_df.index), [10, 20, 30, 40])
        result = model.transform(df.iloc[4:])
        self.assertEqual(result.shape, (1, 1))
        self.assertEqual(list(result.index), [50])
        np.testing.assert_allclose(model.scaler.mean_, [1.5, 3.0])


if __name__ == "__main__":
    unittest.main()
