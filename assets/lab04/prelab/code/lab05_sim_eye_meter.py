"""
SDR Lab eye meter -- source code for a GNU Radio Companion "Python Block".

Input : real two-level signal (e.g. BPSK after the receive filter), `sps` samples per symbol.
Output: one value per block of `nsym` symbols on each of three float outputs
          0: vertical eye opening at the best sampling phase (1 = fully open, 0 = closed)
          1: eye width as a fraction of the symbol period (resolution 1/sps)
          2: index of the best sampling phase (0 ... sps-1)
The opening is (lowest "high" sample - highest "low" sample) / (2 * mean level).
"""
import numpy as np
from gnuradio import gr


class blk(gr.decim_block):
    def __init__(self, sps=10, nsym=500):
        gr.decim_block.__init__(self, name='SDR Lab Eye Meter',
                                in_sig=[np.float32],
                                out_sig=[np.float32, np.float32, np.float32],
                                decim=int(sps) * int(nsym))
        self.sps = int(sps)
        self.nsym = int(nsym)

    def work(self, input_items, output_items):
        n = len(output_items[0])
        size = self.sps * self.nsym
        for i in range(n):
            a = input_items[0][i * size:(i + 1) * size].reshape(self.nsym, self.sps)
            level = np.mean(np.abs(a), axis=0).max() + 1e-12      # mean level at the best phase
            high = np.where(a > 0, a, np.inf).min(axis=0)         # lowest sample of the upper rail
            low = np.where(a < 0, a, -np.inf).max(axis=0)         # highest sample of the lower rail
            opening = (high - low) / (2 * level)
            opening = np.where(np.isfinite(opening), opening, 0.0).clip(min=0.0)
            best = int(np.argmax(opening))
            output_items[0][i] = opening[best]
            output_items[1][i] = np.count_nonzero(opening > 0.05) / self.sps
            output_items[2][i] = best
        return n
