"""Thumbnails for the "More from Nexdose" cards: a crop of each page's own screenshot on a soft color panel.
Run by hand after a page's screenshot changes: python3 thumbs.py (writes assets/thumbs/<name>.webp and .jpg)."""
import os
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "assets", "thumbs")
W, H = 600, 340          # shown at about 300x170, so 2x for sharp screens
PAD, TOP, R = 34, 30, 26

# name: (source image, crop box in the source, panel color top, bottom)
THUMBS = {
    "glp-1-shot-tracker":            ("shots/calendar-logged.jpg", (0, 170, 660, 582),  "#8b5ce6", "#d9c9ff"),
    "injection-site-rotation":       ("shots/body-map.jpg",        (0, 330, 660, 742),  "#14b8a6", "#c4f1ea"),
    "shot-schedule":                 ("shots/calendar.jpg",        (0, 170, 660, 582),  "#3b82f6", "#cfe0ff"),
    "cycle-scheduler":               ("shots/cycle.jpg",           (0, 840, 660, 1252), "#22c55e", "#cdf3da"),
    "printable-shot-log":            ("printables/nexdose-shot-log-preview.jpg", (0, 0, 600, 375), "#f59e0b", "#fde7c0"),
    "ozempic-wegovy-shot-tracker":   ("shots/upcoming.jpg",        (0, 560, 660, 972),  "#ec4899", "#fbd0e6"),
    "mounjaro-zepbound-shot-tracker":("shots/today.jpg",           (0, 140, 660, 552),  "#6366f1", "#d6d7ff"),
    "telehealth-glp-1-tracker":      ("shots/weight.jpg",          (0, 150, 660, 562),  "#0ea5e9", "#c8ecfc"),
    "getting-started-on-glp-1":      ("printables/nexdose-getting-started-checklist-preview.jpg", (0, 0, 600, 375), "#6a3fd6", "#ddd0ff"),
    "glp-1-stomach-tips":            ("printables/nexdose-stomach-comfort-tips-preview.jpg", (0, 0, 600, 375), "#2fa45a", "#cdf3da"),
    "protein-and-fiber-foods":       ("printables/nexdose-protein-fiber-list-preview.jpg", (0, 0, 600, 375), "#f08c1c", "#fde3c4"),
    "glp-1-weight-loss-plateau":     ("printables/nexdose-plateau-checklist-preview.jpg", (0, 0, 600, 375), "#2f7fe0", "#cfe0ff"),
    "injection-site-lumps":          ("printables/nexdose-site-rotation-chart-preview.jpg", (0, 60, 600, 435), "#14a3a8", "#c4f1ea"),
    "keep-muscle-on-glp-1":          ("shots/today-checkins.jpg",  (0, 223, 660, 635),  "#ef4444", "#fdd3d3"),
}


def gradient(c1, c2):
    a, b = Image.new("RGB", (W, H), c1), Image.new("RGB", (W, H), c2)
    mask = Image.linear_gradient("L").resize((W, H))
    return Image.composite(b, a, mask)


def panel_thumb(src, box, c1, c2):
    bg = gradient(c1, c2)
    pw = W - 2 * PAD
    ph = H - TOP + R  # bleeds off the bottom, so its bottom corners are hidden
    im = Image.open(os.path.join(ROOT, "assets", src)).convert("RGB").crop(box)
    im = im.resize((pw, round(im.height * pw / im.width)), Image.LANCZOS).crop((0, 0, pw, ph))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw - 1, ph - 1), R, fill=255)
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((PAD, TOP + 8, PAD + pw, TOP + ph), R, fill=110)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    bg = Image.composite(Image.new("RGB", (W, H), "#1d1433"), bg, shadow)
    bg.paste(im, (PAD, TOP), mask)
    return bg


def recipe_thumb():
    """Three smoothie photos side by side."""
    out = Image.new("RGB", (W, H))
    names = ["banana-con-leche", "tom", "sbb"]
    cw = W // 3
    for i, n in enumerate(names):
        im = Image.open(os.path.join(ROOT, "assets", "russipies", f"{n}.jpg")).convert("RGB")
        s = max(cw / im.width, H / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = (im.width - cw) // 2
        y = (im.height - H) // 2
        out.paste(im.crop((x, y, x + cw, y + H)), (i * cw, 0))
    return out


def guides_thumb():
    """Hub card: three guide printables fanned out on a purple panel."""
    bg = gradient("#472797", "#b79cff")
    names = ["getting-started-checklist", "stomach-comfort-tips", "protein-fiber-list"]
    pw = 170
    for i, n in enumerate(names):
        im = Image.open(os.path.join(ROOT, "assets", "printables", f"nexdose-{n}-preview.jpg")).convert("RGB")
        im = im.resize((pw, round(im.height * pw / im.width)), Image.LANCZOS).convert("RGBA")
        im = im.rotate((i - 1) * -8, resample=Image.BICUBIC, expand=True)
        x = W // 2 - im.width // 2 + (i - 1) * 150
        y = 40 + (abs(i - 1) * 20)
        bg.paste(im, (x, y), im)
    return bg


def save(img, name):
    img.save(os.path.join(OUT, f"{name}.jpg"), quality=82, optimize=True, progressive=True)
    img.save(os.path.join(OUT, f"{name}.webp"), quality=80, method=6)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, (src, box, c1, c2) in THUMBS.items():
        save(panel_thumb(src, box, c1, c2), name)
    save(recipe_thumb(), "protein-smoothie-recipes")
    save(guides_thumb(), "glp-1-guides")
    print("thumbs written to", OUT)
