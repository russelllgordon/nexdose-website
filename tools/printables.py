"""Free printable PDFs: a shot log and a site rotation chart. Zones match the app's Simple body map (12 sites)."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "printables")
LOGO = os.path.join(OUT, "app-icon.png")  # full Nexdose icon with the name
os.makedirs(OUT, exist_ok=True)

PURPLE, INK, MUTED, LINE, SOFT = HexColor("#6a3fd6"), HexColor("#1d1433"), HexColor("#5c5470"), HexColor("#cfc6e6"), HexColor("#ece5fb")
W, H = letter
M = 40
LINK = "www.nexdose.app/?utm_source=printable"
STORE = "https://apps.apple.com/app/apple-store/id6824021246?pt=129632683&ct=printable&mt=8"
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

SITES = ["Right arm (side)", "Left arm (side)", "Right flank", "Left flank",
         "Right abdomen, upper", "Left abdomen, upper", "Right abdomen, lower", "Left abdomen, lower",
         "Right thigh, front", "Right thigh, side", "Left thigh, front", "Left thigh, side"]


def header(c, title, sub):
    L = 64
    c.saveState(); p = c.beginPath(); p.roundRect(W - M - L, H - M - L + 6, L, L, 14); c.clipPath(p, stroke=0)
    c.drawImage(LOGO, W - M - L, H - M - L + 6, L, L); c.restoreState()
    c.linkURL(STORE, (W - M - L, H - M - L + 6, W - M, H - M + 6))
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 22); c.drawString(M, H - M - 18, title)
    c.setFillColor(MUTED); c.setFont("Helvetica", 10)
    words, line, y, maxw = sub.split(), "", H - M - 40, W - 2 * M - L - 20
    for wd in words:
        t = (line + " " + wd).strip()
        if c.stringWidth(t, "Helvetica", 10) > maxw:
            c.drawString(M, y, line); line, y = wd, y - 13
        else:
            line = t
    c.drawString(M, y, line)


def qr(c, x, y, size):
    w = QrCodeWidget(STORE); b = w.getBounds(); bw, bh = b[2] - b[0], b[3] - b[1]
    d = Drawing(size, size, transform=[size / bw, 0, 0, size / bh, 0, 0]); d.add(w)
    renderPDF.draw(d, c, x, y)
    c.linkURL(STORE, (x, y, x + size, y + size))


def footer(c, page=None):
    q = 66
    c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(M, 88, W - M, 88)
    qr(c, W - M - q + 4, 16, q)
    c.setFillColor(PURPLE); c.setFont("Helvetica-Bold", 10.5)
    c.drawString(M, 66, "Rather not use paper? The Nexdose app does this for you.")
    c.setFillColor(INK); c.setFont("Helvetica", 9.5)
    c.drawString(M, 51, "Scan the code to get it free on the App Store, or visit")
    x = M + c.stringWidth("Scan the code to get it free on the App Store, or visit ", "Helvetica", 9.5)
    c.setFillColor(PURPLE); c.drawString(x, 51, "www.nexdose.app")
    c.linkURL("https://" + LINK, (x, 48, x + c.stringWidth("www.nexdose.app", "Helvetica", 9.5), 60))
    c.setFillColor(MUTED); c.setFont("Helvetica", 8)
    c.drawString(M, 30, "Free from Nexdose. For your own records only; not medical advice. Follow your healthcare provider's guidance.")
    if page:
        c.drawString(M, 19, page)


def shot_log():
    c = canvas.Canvas(os.path.join(OUT, "nexdose-shot-log.pdf"), pagesize=letter)
    c.setTitle("Nexdose Shot Log"); c.setAuthor("Nexdose")
    cols = [("Date", 62), ("Time", 46), ("Medicine", 104), ("Dose", 56), ("Site #", 40), ("Weight", 50), ("Notes", 0)]
    tw = W - 2 * M
    cols[-1] = ("Notes", tw - sum(w for _, w in cols[:-1]))
    rows = 26
    for p in (1, 2):
        header(c, "Shot Log", "Write down each shot as you take it. Use the site numbers from the Site Rotation Chart.")
        c.setFillColor(INK); c.setFont("Helvetica", 10)
        y0 = H - M - 76
        c.drawString(M, y0, "Name:"); c.setStrokeColor(LINE); c.line(M + 34, y0 - 2, M + 250, y0 - 2)
        c.drawString(M + 270, y0, "Year:"); c.line(M + 300, y0 - 2, M + 380, y0 - 2)
        top = y0 - 20; rh = (top - 100) / (rows + 1)
        c.setFillColor(PURPLE); c.roundRect(M, top - rh, tw, rh, 4, fill=1, stroke=0)
        x = M; c.setFillColor(white); c.setFont("Helvetica-Bold", 9.5)
        for n, w in cols:
            c.drawString(x + 6, top - rh + 7, n); x += w
        for r in range(rows):
            y = top - rh * (r + 2)
            if r % 2:
                c.setFillColor(SOFT); c.rect(M, y, tw, rh, fill=1, stroke=0)
            c.setFillColor(MUTED); c.setFont("Helvetica", 7)
            c.drawString(M + 3, y + rh - 8, str(r + 1 + (p - 1) * rows))
        c.setStrokeColor(LINE); c.setLineWidth(.6)
        for r in range(rows + 1):
            y = top - rh * (r + 1); c.line(M, y, M + tw, y)
        x = M
        for _, w in cols[:-1]:
            x += w; c.line(x, top - rh, x, top - rh * (rows + 1))
        c.rect(M, top - rh * (rows + 1), tw, rh * rows, fill=0, stroke=1)
        footer(c, f"Page {p} of 2")
        c.showPage()
    c.save()


def rounded(c, x, y, w, h, r, fill, stroke=None):
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke); c.setLineWidth(1.4)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1 if stroke else 0)


def rotation_chart():
    c = canvas.Canvas(os.path.join(OUT, "nexdose-site-rotation-chart.pdf"), pagesize=letter)
    c.setTitle("Nexdose Site Rotation Chart"); c.setAuthor("Nexdose")
    header(c, "Site Rotation Chart", "The 12 sites from the Nexdose body map. Write the date each time you use a site, and spread your shots around.")
    # Body: front-view mannequin line drawing (896x1200 px), left half of the page
    BODY = os.path.join(OUT, "body-front.png")
    s, x0, y0 = 290 / 896, 28, 246
    cx = x0 + 448 * s
    def P(px, py):
        return x0 + px * s, y0 + (1200 - py) * s
    # Zones: (number, centre px, centre py, w px, h px), numbering matches SITES
    zones = [(1, 168, 560, 70, 230), (2, 728, 560, 70, 230),
             (3, 292, 640, 50, 110), (4, 604, 640, 50, 110),
             (5, 398, 575, 90, 85), (6, 498, 575, 90, 85),
             (7, 398, 690, 90, 85), (8, 498, 690, 90, 85),
             (9, 365, 1000, 80, 260), (10, 262, 1000, 70, 260),
             (11, 531, 1000, 80, 260), (12, 634, 1000, 70, 260)]
    zw = HexColor("#e6dcfd")
    for n, px, py, w, h in zones:
        zx, zy = P(px - w / 2, py + h / 2)
        rounded(c, zx, zy, w * s, h * s, 6, zw, HexColor("#b9a3f0"))
    c.drawImage(BODY, x0, y0, 896 * s, 1200 * s, mask="auto")
    for n, px, py, w, h in zones:
        x, y = P(px, py)
        c.setFillColor(PURPLE); c.circle(x, y, 8, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 8.5); c.drawCentredString(x, y - 3, str(n))
    c.setFillColor(MUTED); c.setFont("Helvetica-Oblique", 8.5)
    c.drawCentredString(cx, y0 - 14, "Front view. Your right is on the left of the picture.")
    # Site list with date boxes
    lx, ty = 330, H - M - 92
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 11); c.drawString(lx, ty, "Site")
    c.drawString(lx + 128, ty, "Dates used")
    rh = 37; boxes = 4; bw = (W - M - (lx + 128)) / boxes
    for i, name in enumerate(SITES):
        y = ty - 14 - rh * (i + 1)
        if i % 2 == 0:
            c.setFillColor(SOFT); c.rect(lx - 6, y, W - M - lx + 6, rh, fill=1, stroke=0)
        c.setFillColor(PURPLE); c.circle(lx + 8, y + rh / 2, 8, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 8.5); c.drawCentredString(lx + 8, y + rh / 2 - 3, str(i + 1))
        c.setFillColor(INK); c.setFont("Helvetica", 9.5)
        parts = name.split(", ")
        if len(parts) == 2:
            c.drawString(lx + 22, y + rh / 2 + 2, parts[0] + ","); c.drawString(lx + 22, y + rh / 2 - 10, parts[1])
        else:
            c.drawString(lx + 22, y + rh / 2 - 3, name)
        c.setStrokeColor(LINE); c.setLineWidth(.6)
        for b in range(boxes):
            bx = lx + 128 + b * bw
            c.rect(bx + 2, y + 6, bw - 4, rh - 12, fill=0, stroke=1)
    # Tips
    ty2 = 156
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 10.5); c.drawString(M, ty2, "How to use it")
    c.setFont("Helvetica", 9.5); c.setFillColor(MUTED)
    tips = ["Before each shot, look for the site with the oldest date, or one you haven't used yet.",
            "Write the date in that site's next empty box, and the site number in your Shot Log.",
            "Ask your provider which sites suit your medicine and how far apart to space your shots."]
    for k, t in enumerate(tips):
        c.drawString(M, ty2 - 16 - k * 14, f"{k + 1}.  {t}")
    footer(c)
    c.showPage(); c.save()


if __name__ == "__main__":
    shot_log(); rotation_chart()
