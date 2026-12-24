from pathlib import Path
import cv2 as cv

folder = Path(__file__).resolve().parent
gray = cv.imread(str(folder.parent / "images/image1 (1).png"), 0)
_, ink = cv.threshold(gray, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

# Remove thin bright scratch marks before bridging dark cracks in the ink.
small = cv.getStructuringElement(cv.MORPH_ELLIPSE, (7, 7))
upright = cv.getStructuringElement(cv.MORPH_ELLIPSE, (5, 19))
strokes = cv.morphologyEx(ink, cv.MORPH_OPEN, small)
restored = cv.morphologyEx(strokes, cv.MORPH_CLOSE, upright)
cv.imwrite(str(folder / "restored.png"), restored)
