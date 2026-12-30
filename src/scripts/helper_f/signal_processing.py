"""Signal-processing helpers for the fitness tracker study.

Inputs are numeric samples. Digital filtering is offline (zero-phase),
while PCA is fitted on the supplied frame. Fit transformations on training
sessions only if using them to evaluate a model.
"""
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt, sosfiltfilt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


class low_pass_filter:
    def __init__(self, signal, order, fs, cutoff_freq, time,
                 filter_type="low", analog=False, output="ba"):
        self.signal = np.asarray(signal, dtype=float)
        self.order = order
        self.fs = fs
        self.cutoff_freq = cutoff_freq
        self.time = time
        self.Nf = fs * 0.5
        self.Wn = np.asarray(cutoff_freq) / self.Nf if fs > 0 else None
        self.filter_type = filter_type
        self.analog = analog
        self.output = output
        self._fitted = False

    def fit(self):
        if self.analog:
            raise ValueError("This offline helper applies a digital filter only")
        if self.output not in {"ba", "sos"}:
            raise ValueError("Use output='ba' or 'sos' for filtering samples")
        if self.fs <= 0 or not isinstance(self.order, int) or self.order < 1:
            raise ValueError("Sampling frequency and integer filter order must be positive")
        if not np.all(np.isfinite(self.signal)):
            raise ValueError("Signal contains non-finite values")
        cutoff = np.asarray(self.cutoff_freq, dtype=float)
        if not np.all(np.isfinite(cutoff) & (cutoff > 0) & (cutoff < self.Nf)):
            raise ValueError("Cutoff must be finite, positive and below Nyquist")
        coeff = butter(self.order, self.cutoff_freq, btype=self.filter_type,
                       analog=False, output=self.output, fs=self.fs)
        if self.output == "sos":
            self.sos = coeff
        else:
            self.b, self.a = coeff
        self._fitted = True
        return self

    def transform(self):
        if not self._fitted:
            raise RuntimeError("Call fit() before transform()")
        if self.output == "sos":
            return sosfiltfilt(self.sos, self.signal)
        return filtfilt(self.b, self.a, self.signal)


class pca:
    def __init__(self, df, cols, num_components):
        self.x = df[cols]
        self.cols = cols
        self.n = num_components

    def fit(self):
        self.scaler = StandardScaler()
        self.model = PCA(n_components=self.n)
        values = self.model.fit_transform(self.scaler.fit_transform(self.x))
        self.pc_df = pd.DataFrame(values, index=self.x.index,
                                  columns=[f"pc_{i}" for i in range(self.n)])
        return self

    def transform(self, df):
        """Transform new samples with the already fitted training parameters."""
        if not hasattr(self, "model"):
            raise RuntimeError("Call fit() before transform()")
        values = self.model.transform(self.scaler.transform(df[self.cols]))
        return pd.DataFrame(values, index=df.index,
                            columns=[f"pc_{i}" for i in range(self.n)])
