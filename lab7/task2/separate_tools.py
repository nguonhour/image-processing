from pathlib import Path
import cv2 as cv
import numpy as np

folder = Path(__file__).resolve().parent
gray = cv.imread(str(folder.parent / "images/image2 (1).png"), 0)
_, mask = cv.threshold(gray, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

# A vertical line cannot fit inside a short horizontal contact.
line = cv.getStructuringElement(cv.MORPH_RECT, (1, 77))
opened = cv.morphologyEx(mask, cv.MORPH_OPEN, line)
split = mask.copy()
for x, top, bottom in [(1110, 670, 770), (1520, 520, 750)]:
    split[top:bottom, x-4:x+5] = opened[top:bottom, x-4:x+5]

# Label the two intact pieces first so closing cannot rejoin them.
_, labels, stats, _ = cv.connectedComponentsWithStats(split)
wrench = labels == labels[850, 400]
center = labels == labels[680, 1300]
hammer = split.copy()
hammer[wrench | center] = 0
block = cv.getStructuringElement(cv.MORPH_ELLIPSE, (181, 181))
hammer = cv.morphologyEx(hammer, cv.MORPH_CLOSE, block)

# Along the straight handle, span wider edge notches in its own direction.
shaft = hammer[:, 1980:]
horizontal = cv.getStructuringElement(cv.MORPH_RECT, (301, 1))
hammer[:, 1980:] = cv.morphologyEx(shaft, cv.MORPH_CLOSE, horizontal)
_, parts, sizes, _ = cv.connectedComponentsWithStats(hammer)
hammer = parts == (1 + np.argmax(sizes[1:, cv.CC_STAT_AREA]))
colors = np.zeros((*mask.shape, 3), np.uint8)
for name, region, color in [
    ("wrench", wrench, (155, 175, 35)),
    ("hammer", hammer, (200, 105, 175)),
]:
    colors[region] = color
    cv.imwrite(str(folder / (name + ".png")), region.astype("uint8") * 255)
cv.imwrite(str(folder / "objects.png"), colors)
