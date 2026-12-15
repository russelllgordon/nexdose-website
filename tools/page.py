import os, sys
SITE = "https://www.nexdose.app"
NAV = [("", "Home"), ("whats-new/", "What's new"), ("plus/", "Plus"), ("how-to/", "How-to"), ("glp-1-guides/", "Guides"), ("about/", "About"), ("support/", "Support")]
FOOT = [("glp-1-shot-tracker/", "GLP-1 shot tracker"), ("injection-site-rotation/", "Site rotation"), ("shot-schedule/", "Shot schedule"), ("cycle-scheduler/", "Cycle scheduler"), ("whats-new/", "What's new"), ("glp-1-guides/", "GLP-1 guides"), ("printable-shot-log/", "Free printables"), ("protein-smoothie-recipes/", "Protein smoothies"), ("privacy-policy/", "Privacy Policy"), ("support/", "Support")]
APPSTORE = "https://apps.apple.com/app/id6824021246"
# Flip to True once the Daily check-ins update (Water, Protein, Move) is live on the App Store.
# It turns on the home page "Why these three?" section and the check-in lines on /keep-muscle-on-glp-1/.
CHECKINS_LIVE = True
# App Store Connect provider token (Analytics > Acquisition > Campaigns). Empty until Russ shares it.
PT = "129632683"
# Channels that get their own short link, nexdose.app/go/<name>/, counted as a page in Cloudflare.
SOURCES = ["app", "telegram", "reddit", "instagram", "threads", "facebook", "tiktok", "youtube", "x", "email", "producthunt", "printable", "groups", "discord", "pinterest", "alternativeto", "saashub", "indiehackers", "uneed", "creator", "recipe-cards"]

# Official social profiles: shown in the footer. Add each one as Russ creates it.
SOCIAL = [("Instagram", "https://www.instagram.com/nexdoseapp/"), ("Facebook", "https://www.facebook.com/profile.php?id=61596660748596"), ("Threads", "https://www.threads.com/@nexdoseapp")]

# "More from Nexdose" cards at the bottom of the search and content pages. Thumbnails come from tools/thumbs.py.
PAGES = [
    ("glp-1-shot-tracker/", "GLP-1 shot tracker"),
    ("injection-site-rotation/", "Injection site rotation"),
    ("shot-schedule/", "Shot schedule calendar"),
    ("cycle-scheduler/", "On and off cycles"),
    ("printable-shot-log/", "Free printable shot log"),
    ("ozempic-wegovy-shot-tracker/", "Ozempic® and Wegovy® tracker"),
    ("mounjaro-zepbound-shot-tracker/", "Mounjaro® and Zepbound® tracker"),
    ("telehealth-glp-1-tracker/", "GLP-1 from an online program"),
    ("keep-muscle-on-glp-1/", "Keeping muscle on a GLP-1"),
    ("protein-smoothie-recipes/", "Russipes protein smoothies"),
    ("glp-1-guides/", "All GLP-1 guides"),
    ("getting-started-on-glp-1/", "Getting started on a GLP-1"),
    ("glp-1-stomach-tips/", "Stomach comfort tips"),
    ("protein-and-fiber-foods/", "Protein and fiber foods"),
    ("glp-1-weight-loss-plateau/", "Stuck on a plateau?"),
    ("injection-site-lumps/", "Lumps at injection sites"),
]
BLURB = {
    "glp-1-shot-tracker/": "Never miss your weekly shot.",
    "injection-site-rotation/": "Know where to inject next.",
    "shot-schedule/": "Schedule it once. Nexdose remembers.",
    "cycle-scheduler/": "Cycles that run themselves.",
    "printable-shot-log/": "A free PDF log and site chart to print.",
    "ozempic-wegovy-shot-tracker/": "Your weekly pen, on a calendar.",
    "mounjaro-zepbound-shot-tracker/": "Pen or vial, never miss shot day.",
    "telehealth-glp-1-tracker/": "Prescribed online? Track it here.",
    "keep-muscle-on-glp-1/": "Protein, strength and water, explained.",
    "protein-smoothie-recipes/": "12 homemade shakes with 40+ g protein.",
    "glp-1-guides/": "Plain-language guides with free printables.",
    "getting-started-on-glp-1/": "Your first-weeks checklist.",
    "glp-1-stomach-tips/": "Nausea, constipation, bloating and more.",
    "protein-and-fiber-foods/": "A shopping list with grams per portion.",
    "glp-1-weight-loss-plateau/": "What's normal, and what to check.",
    "injection-site-lumps/": "Why rotating sites helps, and how.",
}


def more_from(slug):
    cards = "".join(
        f'<a class="card more-card" href="../{s}"><picture><source srcset="../assets/thumbs/{s.rstrip("/")}.webp" type="image/webp">'
        f'<img src="../assets/thumbs/{s.rstrip("/")}.jpg" alt="" width="600" height="340" loading="lazy"></picture>'
        f'<div class="more-txt"><h3>{n}</h3><p>{BLURB[s]}</p><div class="more-go">{"Get the recipes" if s.startswith("protein-smoothie") else "Get the PDFs" if s.startswith("printable") else "See all guides" if s == "glp-1-guides/" else "Read more"} &rarr;</div></div></a>'
        for s, n in PAGES if s != slug)
    return f'''<section class="alt"><div class="wrap">
<h2>More from Nexdose</h2>
<div class="grid more-grid">{cards}</div>
</div></section>
'''


# Email list (MailerLite, Nexdose group). Plain HTML form, no MailerLite script and no cookies.
# Double opt-in is on in MailerLite, so nobody is added until they click the confirm email.
SIGNUP_URL = "https://assets.mailerlite.com/jsonp/2245416/forms/206591962394920751/subscribe"
CONSENT = 'Get Russipes, printables and Nexdose updates by email. Unsubscribe anytime. See our <a href="{r}privacy-policy/#email">privacy policy</a>.'
# Sends the form in the background and shows a thank-you, so the visitor stays on the page.
SIGNUP_JS = ("<script>document.addEventListener('submit',function(e){var f=e.target;if(!f.classList||!f.classList.contains('signup-form'))return;"
             "e.preventDefault();var b=f.querySelector('button');b.disabled=true;"
             "fetch(f.action,{method:'POST',body:new FormData(f),mode:'no-cors'}).then(function(){f.classList.add('done')})"
             ".catch(function(){b.disabled=false;f.submit()})})</script>")


def signup_form(page, r="../", button="Send it to me", compact=False):
    """Email-only signup. `page` is saved to the Signup page field so we can see which page works."""
    return f'''<form class="signup-form{" compact" if compact else ""}" action="{SIGNUP_URL}" method="post">
<input type="hidden" name="fields[signup_page]" value="{page}"><input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
<div class="signup-row"><label class="sr-only" for="email-{page}">Email address</label><input id="email-{page}" type="email" name="fields[email]" placeholder="you@example.com" autocomplete="email" required><button class="btn" type="submit">{button}</button></div>
<p class="signup-consent">{CONSENT.format(r=r)}</p>
<p class="signup-thanks" role="status">Almost done. Check your inbox and tap the confirm link to get your first email.</p>
</form>'''


def signup_band(page, heading, text, r="../", button="Send it to me", alt=True):
    """A full-width section with the signup form."""
    return f'''<section{" class=alt" if alt else ""} id="signup"><div class="wrap signup-band">
<div><h2>{heading}</h2><p>{text}</p></div>
{signup_form(page, r, button)}
</div></section>
'''


def store_link(campaign):
    """App Store link tagged with a campaign, so App Store Connect shows installs per channel."""
    return f"{APPSTORE}?pt={PT}&ct={campaign}&mt=8" if PT else APPSTORE

# Cloudflare Web Analytics ignores query strings, so ?utm_source=x visits are sent through /go/x/ to be counted.
UTM_JS = "<script>(function(){try{var q=new URLSearchParams(location.search),s=(q.get('utm_source')||'').toLowerCase();if(%s.indexOf(s)>-1&&location.pathname.indexOf('/go/')<0){location.replace('/go/'+s+'/?to='+encodeURIComponent(location.pathname+location.hash))}}catch(e){}})()</script>" % str(SOURCES).replace(" ", "")

def render(slug, title, desc, body, extra_head=""):
    depth = slug.count("/")
    r = "../" * depth
    nav = "".join(f'<a href="{r}{p}"{" aria-current=page" if p==slug else ""}>{n}</a>' for p, n in NAV)
    foot = "".join(f'<a href="{r}{p}">{n}</a>' for p, n in FOOT) + "".join(f'<a href="{u}" rel="me">{n}</a>' for n, u in SOCIAL)
    url = f"{SITE}/{slug}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
{UTM_JS}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Nexdose">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6824021246">
<meta name="theme-color" content="#6a3fd6">
<link rel="icon" href="{r}assets/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Five iPhones showing Nexdose: calendar, peptide list, levels, weight and supply">
<meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
<link rel="stylesheet" href="{r}assets/style.css?v=18">
{extra_head}</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="{r}"><img src="{r}assets/logo-96.png" alt="" width="32" height="32">Nexdose</a>
<nav class="main" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="foot-signup"><strong>Get Nexdose updates</strong> New Russipes, printables and app news, about twice a month.{signup_form("footer-" + (slug.rstrip("/").replace("/", "-") or "home"), r, "Sign up", compact=True)}</div>
<div>&copy; 2026 Russell Gordon &middot; St. George, Utah<br>Nexdose is a tracking tool only. It does not provide medical advice. Always follow your healthcare provider's guidance.</div>
<nav aria-label="Footer">{foot}<a href="mailto:contact@nexdose.app">contact@nexdose.app</a></nav>
</div></footer>
{SIGNUP_JS}
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "7fc7dd84de7d45c392822e8bfa5e17fb"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''

def write(slug, html):
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug, "index.html") if slug else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)
