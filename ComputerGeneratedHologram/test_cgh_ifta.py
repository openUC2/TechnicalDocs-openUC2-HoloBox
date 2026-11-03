"""python test_cgh_ifta.py  --  smallest check that the IFTA still makes a printable, visible image."""
import tempfile

import numpy as np
from PIL import Image, ImageDraw

from cgh_ifta import ifta, make_target

n = 64
with tempfile.TemporaryDirectory() as d:
    im = Image.new("L", (200, 100), "white")  # black "T" on white paper
    ImageDraw.Draw(im).rectangle((40, 10, 160, 30), fill=0)
    ImageDraw.Draw(im).rectangle((90, 10, 110, 90), fill=0)
    im.save(f"{d}/t.png")
    target, window = make_target(f"{d}/t.png", n)

assert target[: n // 2].sum() == target.sum() > 0  # image only in the upper half, the twin goes below
assert target[window].mean() < 0.5  # black T on white -> bright T on dark

h = ifta(target, window)
I = np.fft.fftshift(np.abs(np.fft.fft2(h)) ** 2)
on, off = I[window & (target > 0)], I[window & (target == 0)]
assert h.dtype == bool and abs(h.mean() - 0.5) < 0.01  # printable 0/1, half toner
assert on.mean() > 15 * off.mean(), on.mean() / off.mean()  # the T lights up, its background stays dark
print(f"ok: contrast {on.mean() / off.mean():.0f}:1, uniformity {on.std() / on.mean():.0%} rms")
