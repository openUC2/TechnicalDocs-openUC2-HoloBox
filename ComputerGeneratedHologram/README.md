# Computer-generated hologram for the laser printer

Turn a picture into a black-and-white mask, print it on laser transparency film, shine a laser through it, and the picture appears on the wall.

```bash
pip install numpy pillow matplotlib
python cgh_ifta.py logo.png            # -> logo_cgh.pdf (print at 100 %), logo_preview.png
python cgh_ifta.py logo.png --dots 4 --size 64   # most laser printers: 85 um pixels, 5.4 mm tile
python test_cgh_ifta.py                # self-check
```

What it does: image → binarize → place in the upper half of the far field (the twin lands in the lower half) → IFTA (weighted Gerchberg–Saxton, grey levels squeezed to 0/1 over the iterations) → 0/1 mask with 50 % toner → tiled and saved at the exact printer scale.

No Python? The same algorithm runs in the browser on the tutorial page.

Tutorial and background: [Print your own hologram](https://docs.openuc2.com/usage/disc/holobox/tutorials/print-a-hologram), [How a printed hologram works](https://docs.openuc2.com/usage/disc/holobox/explanation/computer-generated-holograms)
