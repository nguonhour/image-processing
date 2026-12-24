from pathlib import Path
import cv2 as cv

folder = Path(__file__).resolve().parent
gray = cv.imread(str(folder.parent / "images/image1 (1).png"), 0)
_, ink = cv.threshold(gray, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

# Remove thin bright scratch marks before bridging dark cracks in the ink.
despeckled = cv.medianBlur(ink, 9)
small = cv.getStructuringElement(cv.MORPH_ELLIPSE, (5, 5))
upright = cv.getStructuringElement(cv.MORPH_ELLIPSE, (3, 9))
strokes = cv.morphologyEx(despeckled, cv.MORPH_OPEN, small)
restored = cv.morphologyEx(strokes, cv.MORPH_CLOSE, upright)
# Drop small isolated scratch fragments after repairing the letter strokes.
_, labels, stats, _ = cv.connectedComponentsWithStats(restored)
keep = stats[:, cv.CC_STAT_AREA] >= 240
keep[0] = False
restored = (keep[labels] * 255).astype("uint8")
# The h in "than" is intact and uses the same typeface and size.
# Isolate its component, then align it with the surviving ink in "the".
reference = labels[475, 2110]
x, y, w, h, _ = stats[reference]
glyph = ((labels[y:y+h, x:x+w] == reference) * 255).astype("uint8")
search = restored[665:840, 1348:1464]
scores = cv.matchTemplate(search, glyph, cv.TM_CCORR_NORMED)
_, _, _, (left, top) = cv.minMaxLoc(scores)
target = search[top:top+h, left:left+w]
cv.bitwise_or(target, glyph, dst=target)

cv.imwrite(str(folder / "restored.png"), restored)
