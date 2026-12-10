"""One-page printables for the GLP-1 guides (tools/guides.py). Same look as printables.py.
Run: python3 guide_printables.py  (writes PDFs and -preview.jpg/.webp to assets/printables/)"""
import os, subprocess
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from printables import header, footer, OUT, PURPLE, INK, MUTED, LINE, SOFT, W, H, M

RED = HexColor("#d94040")
COLORS = {"green": HexColor("#2fa45a"), "orange": HexColor("#e07c12"), "blue": HexColor("#2f7fe0"), "pink": HexColor("#d63d74"),
          "teal": HexColor("#128f94"), "purple": PURPLE}
FOOT_Y = 100  # content must stay above the footer rule


def wrap(c, text, x, y, width, font="Helvetica", size=9.5, lead=None, color=INK):
    """Draw wrapped text, return the y below it."""
    lead = lead or size * 1.3
    c.setFillColor(color); c.setFont(font, size)
    line = ""
    for wd in text.split():
        t = (line + " " + wd).strip()
        if c.stringWidth(t, font, size) > width:
            c.drawString(x, y, line); y -= lead; line = wd
        else:
            line = t
    if line:
        c.drawString(x, y, line); y -= lead
    return y


def box(c, x, y, s=8):
    c.setStrokeColor(PURPLE); c.setLineWidth(1); c.roundRect(x, y, s, s, 1.5, fill=0, stroke=1)


def heading(c, x, y, text, color=PURPLE, size=12):
    c.setFillColor(color); c.setFont("Helvetica-Bold", size); c.drawString(x, y, text)
    return y - size - 7


def checklist(c, x, y, width, items, size=10, gap=6):
    for t in items:
        box(c, x, y - 1)
        y = wrap(c, t, x + 14, y, width - 14, size=size) - gap
    return y


def bullets(c, x, y, width, items, size=9.2, gap=3, color=INK):
    for t in items:
        c.setFillColor(color); c.circle(x + 2.5, y + 3, 1.6, fill=1, stroke=0)
        y = wrap(c, t, x + 10, y, width - 10, size=size) - gap
    return y


def call_box(c, y, text, h=46):
    c.setFillColor(HexColor("#fdeeee")); c.setStrokeColor(HexColor("#f0b4b4")); c.setLineWidth(1)
    c.roundRect(M, y - h, W - 2 * M, h, 8, fill=1, stroke=1)
    c.setFillColor(RED); c.setFont("Helvetica-Bold", 10); c.drawString(M + 12, y - 16, "When to call your care team")
    wrap(c, text, M + 12, y - 30, W - 2 * M - 24, size=8.8)
    return y - h - 10


def write_line(c, x, y, w):
    c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(x, y, x + w, y)


def new(name, title):
    c = canvas.Canvas(os.path.join(OUT, name + ".pdf"), pagesize=letter)
    c.setTitle(title); c.setAuthor("Nexdose")
    return c


def getting_started():
    c = new("nexdose-getting-started-checklist", "Nexdose Getting Started on a GLP-1 Checklist")
    header(c, "Getting Started Checklist", "Your first weeks on a GLP-1, on one page. General information, not medical advice. Your care team knows your situation best.")
    colw = (W - 2 * M - 24) / 2
    lx, rx = M, M + colw + 24
    y = H - M - 84
    y = heading(c, lx, y, "1. Before your first shot")
    y = checklist(c, lx, y, colw, ["Read the Medication Guide that came with my medicine", "Read the instructions for my pen", "Asked my care team my questions (below)"])
    y -= 4
    y = heading(c, lx, y, "Questions for my care team", INK, 10.5)
    qs = ["What do I do if I miss a dose?", "How do I store my medicine, at home and traveling?", "How will my dose change over time?",
          "Which side effects are common? Which mean I should call?", "Do my other medicines or supplements need to change?",
          "How much protein and fluid should I aim for?", "Should I start or change exercise?", "When is my next check-in?"]
    y = checklist(c, lx, y, colw, qs, size=10, gap=6)
    y -= 2
    c.setFillColor(MUTED); c.setFont("Helvetica-Oblique", 8.5); c.drawString(lx, y, "My notes:")
    for k in range(6):
        y -= 22; write_line(c, lx, y, colw)
    # right column
    y2 = H - M - 84
    y2 = heading(c, rx, y2, "2. My shot day")
    c.setFillColor(INK); c.setFont("Helvetica", 9.5)
    for lab in ("Day:", "Time:"):
        c.drawString(rx, y2, lab); write_line(c, rx + 34, y2 - 2, colw - 34); y2 -= 24
    y2 = checklist(c, rx, y2, colw, ["Reminder set on my phone or in an app"]) - 6
    y2 = heading(c, rx, y2, "3. My starting point")
    for lab in ("Date:", "Weight:", "Waist:"):
        c.setFillColor(INK); c.setFont("Helvetica", 9.5)
        c.drawString(rx, y2, lab); write_line(c, rx + 44, y2 - 2, colw - 44); y2 -= 24
    y2 = checklist(c, rx, y2, colw, ["Progress photo taken (optional)"]) - 6
    y2 = heading(c, rx, y2, "4. Stock the kitchen")
    y2 = checklist(c, rx, y2, colw, ["Easy protein foods", "A few bland, low-fat foods for queasy days", "Water bottle or drinks I like"]) - 6
    y2 = heading(c, rx, y2, "5. First weeks")
    y2 = checklist(c, rx, y2, colw, ["Small meals, eaten slowly; stop when full", "Protein first at each meal", "Sip fluids all day",
                                     "Go easy on alcohol", "Move every day; strength work if my care team agrees",
                                     "Use a different site for each shot", "Note how I feel after each dose", "Reorder reminder set before I run out"], size=10, gap=6)
    y = min(y, y2) - 14
    call_box(c, y, "If you can't keep fluids down, vomiting or diarrhea won't stop, you have severe stomach pain that won't go away, or anything worries you. In an emergency, call 911.")
    footer(c)
    c.showPage(); c.save()


def stomach():
    c = new("nexdose-stomach-comfort-tips", "Nexdose GLP-1 Stomach Comfort Tips")
    header(c, "Stomach Comfort Tips", "Everyday habits from published expert recommendations for stomach side effects on GLP-1 medicines. Not medical advice.")
    y = H - M - 84
    # every-day strip
    c.setFillColor(SOFT); c.roundRect(M, y - 60, W - 2 * M, 66, 8, fill=1, stroke=0)
    heading(c, M + 12, y - 10, "Every day")
    colw = (W - 2 * M - 36) / 2
    bullets(c, M + 12, y - 28, colw, ["Eat slowly, in smaller portions. Stop when full.", "Smaller meals every 3 to 4 hours can help."], size=9)
    bullets(c, M + 24 + colw, y - 28, colw, ["Sip water or clear drinks all day.", "Keep a food diary to find your triggers."], size=9)
    y -= 80
    gw = (W - 2 * M - 16) / 2
    cards = [
        ("Nausea", "green", ["Bland, low-fat, easy foods", "Skip greasy, spicy or very sweet foods", "Avoid strong smells",
                             "Don't lie down right after eating", "Drink 30 to 60 min before or after meals if drinking with meals is worse",
                             "Ginger or peppermint tea may help", "Go easy on alcohol"]),
        ("Constipation", "orange", ["Plenty of water or sugar-free drinks", "Add fiber from food slowly: prunes, beans, vegetables, whole grains",
                                    "Move every day, even a walk", "Not enough? Ask your care team about other options"]),
        ("Diarrhea", "blue", ["Drink plenty to replace fluids", "For a few days, cut back on high-fiber foods",
                              "Try broth, rice, carrots, ripe peeled fruit", "Avoid large or high-fat meals",
                              "Limit dairy, coffee, alcohol and soda", "Watch for sugar alcohols (sorbitol, xylitol...)"]),
        ("Bloating and gas", "pink", ["Eat slowly; smaller bites", "Fewer fizzy drinks; skip the straw", "Watch sugar alcohols in sugar-free and keto foods",
                                      "Add fiber slowly, with plenty of fluid", "Use your food diary to find triggers"]),
    ]
    ch = 196
    for i, (t, col, items) in enumerate(cards):
        x = M + (i % 2) * (gw + 16)
        top = y - (i // 2) * (ch + 14)
        c.setStrokeColor(COLORS[col]); c.setLineWidth(1.2); c.setFillColor(white)
        c.roundRect(x, top - ch, gw, ch, 8, fill=1, stroke=1)
        c.setFillColor(COLORS[col]); c.roundRect(x, top - 26, gw, 26, 8, fill=1, stroke=0); c.rect(x, top - 26, gw, 10, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 11.5); c.drawString(x + 12, top - 18, t)
        bullets(c, x + 12, top - 46, gw - 24, items, size=10.2, gap=7, color=INK)
    y = y - 2 * ch - 14 - 12
    call_box(c, y, "If you can't keep fluids down, vomiting or diarrhea won't stop, you feel dizzy or pass very little urine, or you have severe stomach pain that won't go away. In an emergency, call 911.")
    footer(c)
    c.showPage(); c.save()


def protein_fiber():
    c = new("nexdose-protein-fiber-list", "Nexdose Protein and Fiber Shopping List")
    header(c, "Protein and Fiber Shopping List", "Grams per portion, rounded, from USDA FoodData Central and the Dietary Guidelines. Brands vary, so check labels.")
    colw = (W - 2 * M - 24) / 2
    P = [("Chicken breast", "3 oz", "26 g"), ("Lean ground beef", "3 oz", "22 g"), ("Salmon", "3 oz", "22 g"), ("Tuna, canned", "3 oz", "20 g"),
         ("Shrimp", "3 oz", "20 g"), ("Greek yogurt, plain", "6 oz", "17 g"), ("Cottage cheese", "1/2 cup", "12-14 g"), ("Beef jerky", "1 oz", "9 g"),
         ("Milk", "1 cup", "8 g"), ("Pumpkin seeds", "1 oz", "8 g"), ("Peanut butter", "2 Tbsp", "7 g"), ("Eggs", "1 large", "6 g")]
    F = [("Navy beans", "1/2 cup", "9.6 g"), ("Green peas", "1 cup", "8.8 g"), ("Raspberries", "1 cup", "8.0 g"), ("Lentils", "1/2 cup", "7.8 g"),
         ("Black or pinto beans", "1/2 cup", "7.5 g"), ("Brussels sprouts", "1 cup", "6.4 g"), ("Chickpeas", "1/2 cup", "6.3 g"),
         ("Sweet potato", "1 cup", "6.3 g"), ("Popcorn", "3 cups", "5.8 g"), ("Pear", "1 medium", "5.5 g"), ("Broccoli", "1 cup", "5.2 g"),
         ("Avocado", "1/2 cup", "5.0 g"), ("Apple, with skin", "1 medium", "4.8 g"), ("Chia seeds", "1 Tbsp", "4.1 g")]

    def col(x, y, title, rows, color, unit):
        c.setFillColor(color); c.roundRect(x, y - 22, colw, 24, 6, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 11); c.drawString(x + 10, y - 14, title)
        c.setFont("Helvetica-Bold", 8.5); c.drawRightString(x + colw - 10, y - 14, unit)
        y -= 40
        for i, (n, p, g) in enumerate(rows):
            if i % 2 == 0:
                c.setFillColor(SOFT); c.rect(x, y - 8, colw, 23, fill=1, stroke=0)
            box(c, x + 6, y - 1)
            c.setFillColor(INK); c.setFont("Helvetica", 9.5); c.drawString(x + 20, y, n)
            c.setFillColor(MUTED); c.setFont("Helvetica", 8.5); c.drawString(x + colw - 110, y, p)
            c.setFillColor(INK); c.setFont("Helvetica-Bold", 9.5); c.drawRightString(x + colw - 8, y, g)
            y -= 23
        return y

    top = H - M - 84
    y1 = col(M, top, "Protein", P, COLORS["pink"], "PROTEIN")
    y2 = col(M + colw + 24, top, "Fiber", F, COLORS["green"], "FIBER")
    y = min(y1, y2) - 8
    y = heading(c, M, y, "Two for one: protein + fiber")
    both = "Lentils (9 g + 7.8 g)  ·  Green peas (9 g + 8.8 g)  ·  Edamame (9 g + 4.1 g)  ·  Black beans (8 g + 7.5 g)  ·  Quinoa (8 g + 5 g)  ·  Chickpeas (7 g + 6.3 g)  ·  Almonds (6 g + 3.5 g)"
    y = wrap(c, both, M, y, W - 2 * M, size=10) - 10
    y = heading(c, M, y, "Add fiber without the bloat")
    y = bullets(c, M, y, W - 2 * M, ["Go slowly: add a little at a time over a few weeks, and drink more as you add more.",
                                     "Having diarrhea? Cut back on high-fiber foods for a few days until it settles.",
                                     "How much protein and fiber is right for you? Ask your care team or a registered dietitian."], size=10, gap=5)
    footer(c)
    c.showPage(); c.save()


def plateau():
    c = new("nexdose-plateau-checklist", "Nexdose Plateau Check-in Sheet")
    header(c, "Plateau Check-in Sheet", "Weight loss usually slows over time. Check the basics, track more than the scale, and bring this sheet to your care team.")
    y = H - M - 84
    colw = (W - 2 * M - 24) / 2
    y = heading(c, M, y, "Check the basics")
    ya = checklist(c, M, y, colw, ["Every shot on the right day this month", "Portions and snacks haven't crept up", "Protein first at each meal"])
    yb = checklist(c, M + colw + 24, y, colw, ["Strength training on 2 or more days a week", "Moving more through the day", "Drinking enough fluids"])
    y = min(ya, yb) - 14
    y = heading(c, M, y, "6-week log")
    y = wrap(c, "Weigh at the same time of day. Look at the trend over weeks, not one morning.", M, y, W - 2 * M, size=9, color=MUTED) - 4
    cols = [("Week", 34), ("Date", 56), ("Weight", 54), ("Waist", 50), ("Shots on time", 64), ("Protein days", 60), ("Strength days", 64), ("Notes", 0)]
    tw = W - 2 * M
    cols[-1] = ("Notes", tw - sum(w for _, w in cols[:-1]))
    rh = 38
    c.setFillColor(PURPLE); c.roundRect(M, y - 22, tw, 24, 4, fill=1, stroke=0)
    x = M; c.setFillColor(white); c.setFont("Helvetica-Bold", 8.5)
    for n, w in cols:
        c.drawString(x + 5, y - 13, n); x += w
    top = y - 22
    for r in range(6):
        yy = top - rh * (r + 1)
        if r % 2:
            c.setFillColor(SOFT); c.rect(M, yy, tw, rh, fill=1, stroke=0)
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 10); c.drawCentredString(M + 17, yy + 15, str(r + 1))
    c.setStrokeColor(LINE); c.setLineWidth(.6)
    for r in range(7):
        c.line(M, top - rh * r, M + tw, top - rh * r)
    x = M
    for _, w in cols[:-1]:
        x += w; c.line(x, top, x, top - rh * 6)
    c.rect(M, top - rh * 6, tw, rh * 6, fill=0, stroke=1)
    y = top - rh * 6 - 26
    y = heading(c, M, y, "Wins that aren't on the scale")
    for k in range(3):
        y -= 20; write_line(c, M, y, W - 2 * M)
    y -= 6
    y -= 10
    y = heading(c, M, y, "For my care team")
    y = wrap(c, "Please don't change your dose or schedule on your own. Questions to bring:", M, y, W - 2 * M, size=9, color=MUTED) - 2
    y = bullets(c, M, y, W - 2 * M, ["My weight hasn't changed in ___ weeks. Is that expected for me?", "Is my plan still right for me?"], size=9.2)
    footer(c)
    c.showPage(); c.save()


def preview(name):
    pdf = os.path.join(OUT, name + ".pdf")
    base = os.path.join("/tmp", name)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", pdf, base], check=True)
    from PIL import Image
    im = Image.open(base + ".png").convert("RGB")
    im = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name + "-preview.jpg"), quality=82, optimize=True, progressive=True)
    im.save(os.path.join(OUT, name + "-preview.webp"), quality=80, method=6)


if __name__ == "__main__":
    for f, n in ((getting_started, "nexdose-getting-started-checklist"), (stomach, "nexdose-stomach-comfort-tips"),
                 (protein_fiber, "nexdose-protein-fiber-list"), (plateau, "nexdose-plateau-checklist")):
        f(); preview(n)
    print("guide printables written")
