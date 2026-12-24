"""Compare rectangular closings on the damaged h in the fourth text line."""
from pathlib import Path
import cv2 as cv
import numpy as np

folder = Path(__file__).resolve().parent
gray = cv.imread(str(folder.parent / "images/image1 (1).png"), 0)
_, binary = cv.threshold(gray, 127, 255, cv.THRESH_BINARY)
# Process the page first so pixels outside the crop supply border context.
window = np.s_[635:850, 1332:1485]
cases = [
    ("Original", None, (1, 1)),
    ("Close 1 x 5", cv.MORPH_CLOSE, (1, 5)),
    ("Close 5 x 5", cv.MORPH_CLOSE, (5, 5)),
    ("Close 1 x 11", cv.MORPH_CLOSE, (1, 11)),
    ("Dilate 1 x 21", cv.MORPH_DILATE, (1, 21)),
    ("Close 1 x 21", cv.MORPH_CLOSE, (1, 21)),
]
sheet = np.full((1000, 990), 249, np.uint8)
for index, (title, operation, size) in enumerate(cases):
    kernel = cv.getStructuringElement(cv.MORPH_RECT, size)
    page = binary if operation is None else cv.morphologyEx(binary, operation, kernel)
    crop = page[window]
    if size == (1, 21) and operation == cv.MORPH_CLOSE:
        cv.imwrite(str(folder / "h_closed.png"), crop)
    x = 12 + (index % 3) * 330
    y = (index // 3) * 500
    cv.putText(sheet, title, (x, y + 40), cv.FONT_HERSHEY_SIMPLEX,
               0.95, 28, 2, cv.LINE_AA)
    sheet[y+55:y+485, x:x+306] = cv.resize(
        crop, (306, 430), interpolation=cv.INTER_NEAREST)
cv.imwrite(str(folder / "h_comparison.png"), sheet)
