"""Printable Russipes recipe cards: 12 protein smoothies, two half-letter cards per page.
Photos: drop square images in assets/printables/russipies/<slug>.jpg (or .png); a coloured tile is used until then.
Macros are estimates (whey/plant isolate ~120 kcal / 24 g protein per scoop, collagen ~70 kcal / 18 g per 2 tbsp)."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "printables")
PHOTOS = os.path.join(OUT, "russipies")
LOGO = os.path.join(OUT, "app-icon.png")
PURPLE, INK, MUTED, LINE, SOFT = HexColor("#6a3fd6"), HexColor("#1d1433"), HexColor("#5c5470"), HexColor("#cfc6e6"), HexColor("#ece5fb")
W, H = letter
CH = H / 2  # each card is 8.5 x 5.5 in
P = 26
STORE = "https://apps.apple.com/app/apple-store/id6824021246?pt=129632683&ct=recipe-cards&mt=8"
SITE = "https://www.nexdose.app/?utm_source=recipe-cards"

STEPS = ["Base: pour in the liquids, then any fresh fruit or nut butter. Want it sweeter? Add 2 to 4 tbsp creamer to a shake, or a little honey to a fruit smoothie.",
         "Powders: add protein powder, collagen and any spices.",
         "Chill & blend: frozen fruit or ice goes in last. Blend on high until smooth."]
TIP = "Make it yours: add \u00bd cup plain Greek yogurt for a tangy, yogurty taste and extra protein. Add-ins aren't counted in the macros."

R = [
 dict(slug="banana-con-leche", name="Banana con Leche", aka="“Banana Drink”", tint="#f3d99b",
      story="Growing up, my dad introduced our family to a drink he learned in Argentina, Banana con leche. Today our kids call it “Banana Drink.” This is my high-protein version, and easily my #1.",
      m=(405, 49, 41, 6),
      ing=["4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk", "1 medium banana (about 118 g)", "1 tsp (5 ml) pure vanilla extract",
           "1 tsp (2.5 g) ground cinnamon", "1 scoop (about 30 g) vanilla protein powder", "2 tbsp (about 20 g) collagen peptides", "½ to 1 cup ice cubes"]),
 dict(slug="tom", name="TOM", aka="Tangerine Orange Mango", tint="#f7b45a",
      story="I'm not a mango fan, but my wife is. I like frozen fruit instead of ice for more flavor, so she talked me into frozen mango chunks and... I love it.",
      m=(400, 45, 54, 2),
      ing=["4 fl oz (120 ml) tangerine juice", "4 fl oz (120 ml) orange juice", "1 scoop (about 30 g) vanilla or unflavored protein powder",
           "2 tbsp (about 20 g) collagen peptides", "1 cup (165 g) frozen mango chunks"]),
 dict(slug="tropical", name="Tropical", aka="Strawberry Orange Pineapple", tip="Want it more like a milkshake? Add a banana.", tint="#f59a8c",
      story="Who doesn't love the original Americanized tropical juice? It's even better packed with protein.",
      m=(365, 44, 46, 2),
      ing=["4 fl oz (120 ml) pineapple juice", "4 fl oz (120 ml) orange juice", "1 scoop (about 30 g) vanilla or unflavored protein powder",
           "2 tbsp (about 20 g) collagen peptides", "1 cup (150 g) frozen strawberries"]),
 dict(slug="iced-espresso", name="Iced Russpresso", aka="Coffee", tip="Want to amp up the coffee flavor? Add an extra shot or a spoon of freeze-dried coffee.", tint="#b98a6a",
      story="Some mornings I don't have time to make espresso and a smoothie, so why not combine the two?",
      m=(285, 48, 12, 5),
      ing=["2 fl oz (60 ml) double shot espresso, cooled", "4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk",
           "1 scoop (about 30 g) vanilla, mocha or unflavored protein powder", "2 tbsp (about 20 g) collagen peptides", "1 cup ice cubes"]),
 dict(slug="horchata", name="Horchata", aka="Rice Milk", long="Growing up, my mom heated leftover rice in milk, then added vanilla, cinnamon and sugar. We called it “Rice Milk.” It wasn't until later that I tasted horchata and thought, “Rice Milk!” Horchata sounds better.", tint="#d8c3a0",
      story="My mom heated leftover rice in milk with vanilla, cinnamon and sugar. We called it “Rice Milk.” Then I tasted horchata. Horchata sounds better.",
      m=(320, 43, 28, 4),
      ing=["8 fl oz (240 ml) rice milk", "1 tsp (5 ml) pure vanilla extract", "1 tsp (2.5 g) ground cinnamon",
           "1 scoop (about 30 g) vanilla protein powder", "2 tbsp (about 20 g) collagen peptides", "1 cup ice cubes"]),
 dict(slug="pb-jb", name="PB-JB", aka="Peanut Butter Jelly Banana", tint="#c98a9a",
      story="When my kids were young, we had bananas about to go bad, so I sliced them onto a PBJ. They loved it, and PBJB is still a family favorite.",
      m=(590, 58, 63, 15), mnote="with 1 cup berries and 1½ tbsp PB powder",
      ing=["4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk", "1 medium banana (about 118 g)", "1 tbsp (16 g) creamy peanut butter",
           "1 to 2 tbsp (6.5 to 13 g) peanut butter powder", "1 scoop (about 30 g) vanilla or chocolate protein powder",
           "2 tbsp (about 20 g) collagen peptides", "1 cup (140 g) frozen berries (or 2 tbsp fruit jelly + ½ cup ice)"]),
 dict(slug="sbb", name="The Smurf", aka="Strawberry Blueberry Banana", tint="#9c8fd6",
      story="Blueberry by itself is a bit “vanilla.” Raspberry seeds annoyed me, so I switched to strawberries and never looked back. The banana? Because, you know, banana!",
      m=(515, 50, 71, 7),
      ing=["4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk", "1 medium banana (about 118 g)", "1 scoop (about 30 g) vanilla protein powder",
           "2 tbsp (about 20 g) collagen peptides", "1 cup (150 g) frozen strawberries", "1 cup (148 g) frozen blueberries"]),
 dict(slug="cherry-banana", name="Cherry Banana Jubilee", aka="", tip="Add ¼ tsp almond extract to bring out the cherry.", tint="#b0405a",
      story="Surprisingly, cherry by itself isn't craveable for me. It needs some creaminess, so I added banana.",
      m=(485, 50, 64, 6),
      ing=["4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk", "1 medium banana (about 118 g)",
           "1 scoop (about 30 g) vanilla or chocolate protein powder", "2 tbsp (about 20 g) collagen peptides", "1 cup (155 g) frozen dark sweet cherries"]),
 # Nos. 9-12 (2026-12-10), Russ's stories.
 dict(slug="pb-chocaramel", name="PB ChoCaramel", aka="Peanut Butter Chocolate Caramel", tint="#a8724e",
      tip="No frozen fruit here, so use the full cup of ice for a thick shake.",
      story="Remember when salted caramel wasn't a thing? Feel free to add a pinch of salt to this morning favorite. And why add caramel sauce carbs when the caramel is already in the creamer?",
      m=(485, 55, 29, 17), mnote="with 1½ tbsp PB powder and the caramel creamer",
      ing=["4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk", "2 tbsp (30 ml) caramel coffee creamer",
           "1 tbsp (16 g) creamy peanut butter", "1 to 2 tbsp (6.5 to 13 g) peanut butter powder", "1 scoop (about 30 g) chocolate protein powder",
           "2 tbsp (about 20 g) collagen peptides", "½ to 1 cup ice cubes"]),
 dict(slug="russ-o-lada", name="Russ-O-Lada", aka="Piña Colada", tint="#f2dc8c",
      story="This one will almost tempt you to add rum! Go ahead, I won't tell. Just don't drink and drive after.",
      m=(425, 44, 36, 13), mnote="with 1½ tbsp coconut cream",
      ing=["8 fl oz (240 ml) unsweetened coconut milk (the carton kind)", "2 fl oz (60 ml) pineapple juice", "1 to 2 tbsp (15 to 30 g) canned coconut cream",
           "1 scoop (about 30 g) vanilla protein powder", "2 tbsp (about 20 g) collagen peptides", "1 cup (165 g) frozen pineapple chunks"]),
 dict(slug="purple-cow", name="Purple Cow", aka="Grape Vanilla Shake", tint="#8c5fb8",
      tip="Want fewer calories and carbs? Use less concentrate, and freeze no-sugar-added Concord grape juice into ice cubes to keep the grape flavor.",
      story="When I was 12, I had my first Purple Cow milkshake and fell in love. This is my protein nod to that old memory. It's a splurge, so I don't make it often.",
      m=(730, 50, 123, 6), mnote="with 2% milk",
      ing=["8 fl oz (240 ml) 2% or whole milk", "6 fl oz (180 ml) frozen grape juice concentrate, thawed and undiluted",
           "1 scoop (about 30 g) vanilla protein powder", "2 tbsp (about 20 g) collagen peptides", "½ to 1 cup ice cubes"]),
 dict(slug="chocolate-coffee-chunk", name="Chocolate Coffee Chunk", aka="Mocha Chip", tint="#6b4a3a",
      tip="Don't want the chunks? Swap the chips for 2 tbsp chocolate syrup or cocoa powder, to taste. Otherwise, add the chips last and pulse for fine chunks.",
      story="You bought all that chocolate protein powder, so you might as well dress it up, protein style!",
      m=(425, 49, 30, 14), mnote="with 2% milk, not chocolate milk",
      ing=["2 fl oz (60 ml) double shot espresso, cooled", "4 fl oz (120 ml) unsweetened oat milk", "4 fl oz (120 ml) 2% milk or chocolate milk",
           "1 scoop (about 30 g) chocolate protein powder", "2 tbsp (about 20 g) collagen peptides",
           "2 tbsp (about 30 g) dark chocolate chips", "½ to 1 cup ice cubes"]),
]


def wrap(c, text, font, size, maxw):
    out, line = [], ""
    for wd in text.split():
        t = (line + " " + wd).strip()
        if c.stringWidth(t, font, size) > maxw and line:
            out.append(line); line = wd
        else:
            line = t
    if line:
        out.append(line)
    return out


def qr(c, x, y, size, url):
    w = QrCodeWidget(url); b = w.getBounds(); bw, bh = b[2] - b[0], b[3] - b[1]
    d = Drawing(size, size, transform=[size / bw, 0, 0, size / bh, 0, 0]); d.add(w)
    renderPDF.draw(d, c, x, y); c.linkURL(url, (x, y, x + size, y + size))


def photo(c, r, x, y, s):
    c.saveState(); p = c.beginPath(); p.roundRect(x, y, s, s, 14); c.clipPath(p, stroke=0)
    img = next((os.path.join(PHOTOS, r["slug"] + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(PHOTOS, r["slug"] + e))), None)
    if img:
        c.drawImage(img, x, y, s, s, preserveAspectRatio=True, anchor="c")
    else:
        c.setFillColor(HexColor(r["tint"])); c.rect(x, y, s, s, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 20); c.drawCentredString(x + s / 2, y + s / 2 - 4, r["name"])
        c.setFont("Helvetica", 9); c.drawCentredString(x + s / 2, y + s / 2 - 20, "photo coming")
    c.restoreState()


def card(c, r, n, y0):
    x0 = P; top = y0 + CH - P
    s = 196
    photo(c, r, x0, top - s, s)
    my = top - s - 14
    c.setFillColor(SOFT); c.roundRect(x0, my - 62, s, 62, 10, fill=1, stroke=0)
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 17); c.drawString(x0 + 12, my - 24, f"~{r['m'][0]} kcal")
    c.setFillColor(MUTED); c.setFont("Helvetica", 7.5); c.drawRightString(x0 + s - 10, my - 22, "estimate, 1 smoothie")
    for i, (lab, v) in enumerate([("Protein", r["m"][1]), ("Carbs", r["m"][2]), ("Fat", r["m"][3])]):
        cx = x0 + 12 + i * 62
        c.setFillColor(PURPLE if i == 0 else INK); c.setFont("Helvetica-Bold", 12.5); c.drawString(cx, my - 44, f"{v} g")
        c.setFillColor(MUTED); c.setFont("Helvetica", 8); c.drawString(cx, my - 55, lab)
    if r.get("mnote"):
        c.setFont("Helvetica-Oblique", 7); c.drawString(x0, my - 72, "Macros " + r["mnote"] + ".")
    rx = x0 + s + 22; rw = W - P - rx
    c.setFillColor(PURPLE); c.setFont("Helvetica-Bold", 8.5)
    c.drawString(rx, top - 8, f"RUSSIPES  ·  NO. {n}")
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 22); c.drawString(rx, top - 32, r["name"])
    y = top - 50
    if r["aka"]:
        c.setFillColor(MUTED); c.setFont("Helvetica", 11.5)
        c.drawString(rx, top - 48, r["aka"])
        y = top - 66
    c.setFillColor(MUTED); c.setFont("Helvetica-Oblique", 9.5)
    for ln in wrap(c, r["story"], "Helvetica-Oblique", 9.5, rw):
        c.drawString(rx, y, ln); y -= 12.5
    y -= 8
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 10.5); c.drawString(rx, y, "Ingredients"); y -= 15
    c.setFont("Helvetica", 9.5)
    for it in r["ing"]:
        c.setFillColor(PURPLE); c.circle(rx + 3, y + 3, 1.9, fill=1, stroke=0)
        c.setFillColor(INK)
        for ln in wrap(c, it, "Helvetica", 9.5, rw - 14):
            c.drawString(rx + 12, y, ln); y -= 12.5
    y -= 7
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 10.5); c.drawString(rx, y, "Blend"); y -= 15
    for i, st in enumerate(STEPS):
        c.setFillColor(PURPLE); c.circle(rx + 5, y + 3, 5.5, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 7); c.drawCentredString(rx + 5, y + 0.6, str(i + 1))
        c.setFillColor(INK); c.setFont("Helvetica", 9)
        for ln in wrap(c, st, "Helvetica", 9, rw - 16):
            c.drawString(rx + 16, y, ln); y -= 11.5
        y -= 2
    y -= 4
    c.setFillColor(MUTED); c.setFont("Helvetica-Oblique", 8.5)
    for ln in wrap(c, ("Tip: " + r["tip"]) if r.get("tip") else TIP, "Helvetica-Oblique", 8.5, rw):
        c.drawString(rx, y, ln); y -= 11
    fy = y0 + 14
    c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(P, fy + 36, W - P, fy + 36)
    q = 30; qr(c, W - P - q, fy, q, STORE)
    L = 24
    c.saveState(); p = c.beginPath(); p.roundRect(P, fy + 4, L, L, 6); c.clipPath(p, stroke=0)
    c.drawImage(LOGO, P, fy + 4, L, L); c.restoreState(); c.linkURL(STORE, (P, fy + 4, P + L, fy + 4 + L))
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 8.5)
    c.drawString(P + L + 8, fy + 18, "From Russ, maker of Nexdose, the free shot schedule tracker.")
    t = "Scan for the App Store, or visit "
    c.setFont("Helvetica", 8.5); c.drawString(P + L + 8, fy + 7, t)
    lx = P + L + 8 + c.stringWidth(t, "Helvetica", 8.5)
    c.setFillColor(PURPLE); c.drawString(lx, fy + 7, "www.nexdose.app")
    c.linkURL(SITE, (lx, fy + 4, lx + c.stringWidth("www.nexdose.app", "Helvetica", 8.5), fy + 16))
    c.setFillColor(MUTED); c.setFont("Helvetica", 6.6)
    for i, ln in enumerate(["Macros are estimates and vary by brand. Food ideas only,",
                            "not medical or nutrition advice. Ask your care team what's right for you."]):
        c.drawString(P + 310, fy + 18 - i * 9, ln)


def build():
    path = os.path.join(OUT, "russipes-recipe-cards.pdf")
    c = canvas.Canvas(path, pagesize=letter)
    c.setTitle("Russipes: Protein Smoothie Recipe Cards"); c.setAuthor("Nexdose")
    for i in range(0, len(R), 2):
        for j, y0 in ((0, CH), (1, 0)):
            card(c, R[i + j], i + j + 1, y0)
        c.setStrokeColor(LINE); c.setDash(4, 4); c.setLineWidth(.6); c.line(12, CH, W - 12, CH); c.setDash()
        c.setFillColor(MUTED); c.setFont("Helvetica", 6.5); c.drawString(14, CH + 3, "cut here")
        c.showPage()
    c.save(); return path


if __name__ == "__main__":
    print(build())
