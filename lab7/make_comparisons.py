"""Build a before/after sheet beside each task's full-resolution output."""
from pathlib import Path
from shutil import copyfile

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
# All crop coordinates refer to pixels in the original, full-size input.
CASES = [
    ("Repair broken text", "images/image1 (1).png", "restored",
     (900, 635, 1800, 860), "The h in 'the' uses surviving strokes and an aligned h from 'than'."),
    ("Separate the tools", "images/image2 (1).png", "objects",
     (1840, 470, 2816, 915), "Trace the upper and lower edges of the repaired handle."),
    ("Clean a fingerprint", "images/image3 (1).png", "cleaned",
     (180, 65, 425, 205), "Follow the curved ridges and the dark valleys between them."),
    ("Extract a plate boundary", "task4/plate.png", "boundary",
     (260, 32, 385, 137), "The thin contour follows the outer edge and the drilled hole."),
    ("Recover a form grid", "task5/form.png", "grid",
     (10, 52, 248, 141), "The horizontal rule survives while the cell entry disappears."),
]


def font(size):
    try:
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def panel(sheet, img, left, top, width, height, crop=None, mark=None):
    img = img.convert("RGB")
    if crop:
        img = img.crop(crop)
    scale = min(width / img.width, height / img.height)
    size = (round(img.width * scale), round(img.height * scale))
    resized = img.resize(size, Image.Resampling.NEAREST if crop
                         else Image.Resampling.LANCZOS)
    if mark:
        box = tuple(round(coord * scale) for coord in mark)
        ImageDraw.Draw(resized).rectangle(box, outline="#ffb547", width=3)
    sheet.paste(resized, (left + (width - size[0]) // 2, top))


for i, (title, source, output, crop, caption) in enumerate(CASES, 1):
    folder = ROOT / f"task{i}"
    original = Image.open(ROOT / source)
    result = Image.open(folder / (output + ".png"))
    sheet = Image.new("RGB", (1600, 1240), "#f7faf9")
    draw = ImageDraw.Draw(sheet)
    draw.text((40, 28), f"Task {i}   /   {title}", font=font(43), fill="#17353b")
    for x, img, heading in [(40, original, "Input"), (820, result, "Result")]:
        draw.text((x, 102), heading, font=font(33), fill="#12675e")
        panel(sheet, img, x, 161, 740, 490, mark=crop)
        panel(sheet, img, x, 744, 740, 445, crop=crop)
    draw.text((40, 657), "Inside the outlined area", font=font(34), fill="#12675e")
    draw.text((40, 1184), caption, font=font(27), fill="#17353b")
    sheet.save(folder / "comparison.png")

    output_folder = ROOT / "output" / folder.name
    output_folder.mkdir(parents=True, exist_ok=True)
    for image_path in folder.glob("*.png"):
        copyfile(image_path, output_folder / image_path.name)
