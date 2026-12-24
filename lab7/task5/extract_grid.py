from pathlib import Path
import cv2 as cv
import numpy as np

folder = Path(__file__).resolve().parent
# Custom binary form for detecting cell dividers in a scanned inventory sheet.
form = np.zeros((250, 550), np.uint8)
xs, ys = [20, 220, 360, 530], [20, 72, 124, 176, 228]
for x in xs:
    cv.line(form, (x, ys[0]), (x, ys[-1]), 255, 2)
for y in ys:
    cv.line(form, (xs[0], y), (xs[-1], y), 255, 2)
rows = [("Item", "Stock", "Unit"), ("Bolts", "42", "pcs"),
        ("Wire", "12", "m"), ("Tape", "8", "rolls")]
for top, row in zip(ys, rows):
    for left, value in zip(xs, row):
        cv.putText(form, value, (left+14, top+33),
                   cv.FONT_HERSHEY_SIMPLEX, 0.7, 255, 2)
cv.imwrite(str(folder / "form.png"), form)

horizontal = cv.getStructuringElement(cv.MORPH_RECT, (55, 1))
vertical = cv.getStructuringElement(cv.MORPH_RECT, (1, 55))
across = cv.morphologyEx(form, cv.MORPH_OPEN, horizontal)
down = cv.morphologyEx(form, cv.MORPH_OPEN, vertical)
cv.imwrite(str(folder / "grid.png"), cv.bitwise_or(across, down))
