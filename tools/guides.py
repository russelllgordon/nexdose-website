"""GLP-1 help guides: plain-language pages Russ can send people who ask in groups, each with a free printable.
Rules (Russ 2026-12-10): general information only, every figure attributed to a published source, no promises or
results claims, no dose instructions, point to the care team, no peptide or drug brand names.
Skipped on purpose: how to inject, and reconstitution math (medical advice)."""
import json
from page import render, write, store_link, more_from

# ---------------------------------------------------------------- sources
SRC = {
    "adv": ("Mozaffarian D, et al. Nutritional priorities to support GLP-1 therapy for obesity: a joint advisory from the American College of Lifestyle Medicine, the American Society for Nutrition, the Obesity Medicine Association, and The Obesity Society. 2025.",
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC12125019/"),
    "gi": ("Gorgojo-Martínez JJ, et al. Clinical recommendations to manage gastrointestinal adverse events in patients treated with GLP-1 receptor agonists: a multidisciplinary expert consensus. Journal of Clinical Medicine. 2022.",
           "https://pmc.ncbi.nlm.nih.gov/articles/PMC9821052/"),
    "cc": ("Cleveland Clinic. Lipohypertrophy.",
           "https://my.clevelandclinic.org/health/diseases/22928-lipohypertrophy"),
    "hs": ("Hirsch LJ, Strauss KW. The injection technique factor: what you don't know or teach can make a difference. Clinical Diabetes. 2019.",
           "https://pmc.ncbi.nlm.nih.gov/articles/PMC6640874/"),
    "mlp": ("MedlinePlus (U.S. National Library of Medicine). Semaglutide injection.",
            "https://medlineplus.gov/druginfo/meds/a618008.html"),
    "dga": ("U.S. Department of Agriculture and U.S. Department of Health and Human Services. Dietary Guidelines for Americans, 2025-2030.",
            "https://cdn.realfood.gov/DGA.pdf"),
    "fib": ("Dietary Guidelines for Americans. Food sources of dietary fiber.",
            "https://www.dietaryguidelines.gov/resources/2020-2025-dietary-guidelines-online-materials/food-sources-select-nutrients/food-0"),
    "fda": ("U.S. Food and Drug Administration. Interactive Nutrition Facts Label: dietary fiber.",
            "https://www.accessdata.fda.gov/scripts/interactivenutritionfactslabel/dietary-fiber.cfm"),
    "fdc": ("U.S. Department of Agriculture. FoodData Central.",
            "https://fdc.nal.usda.gov/"),
    "cdc": ("Centers for Disease Control and Prevention. Adult activity: an overview (Physical Activity Guidelines for Americans).",
            "https://www.cdc.gov/physical-activity-basics/guidelines/adults.html"),
    "mayo": ("Mayo Clinic. Getting past a weight-loss plateau.",
             "https://www.mayoclinic.org/healthy-lifestyle/weight-loss/in-depth/weight-loss-plateau/art-20044615"),
    "hm": ("Houston Methodist. Not losing weight on a GLP-1? Here's what could be happening. 2026.",
           "https://www.houstonmethodist.org/blog/articles/2026/jun/not-losing-weight-on-a-glp-1-here-s-what-could-be-happening/"),
}

# ---------------------------------------------------------------- icons (Lucide-style, 24x24)
IC = {
    "lump": '<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><path d="M9 9h.01M15 9h.01"/>',
    "rotate": '<path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/>',
    "hand": '<path d="M18 11V6a2 2 0 0 0-4 0M14 10V4a2 2 0 0 0-4 0v2M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>',
    "needle": '<path d="m18 2 4 4M17 7l3-3M19 9 8.7 19.3c-1 1-2.5 1-3.4 0l-.6-.6c-1-1-1-2.5 0-3.4L15 5M9 11l4 4M5 19l-3 3M14 4l6 6"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "list": '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "scale": '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1ZM2 16l3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10M12 3v18M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
    "cart": '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
    "water": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
    "protein": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    "strength": '<path d="M6.5 6.5v11M17.5 6.5v11M3 9.5v5M21 9.5v5M6.5 12h11"/>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
    "nausea": '<circle cx="12" cy="12" r="10"/><path d="M16 16s-1.5-2-4-2-4 2-4 2"/><path d="M9 9h.01M15 9h.01"/>',
    "slow": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "wind": '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2M9.6 4.6A2 2 0 1 1 11 8H2M12.6 19.4A2 2 0 1 0 14 16H2"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4M12 17h.01"/>',
    "note": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "trend": '<path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/>',
    "ruler": '<path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"/><path d="m14.5 12.5 2-2M11.5 9.5l2-2M8.5 6.5l2-2M17.5 15.5l2-2"/>',
    "walk": '<circle cx="13" cy="4" r="2"/><path d="m9 20 3-6 3 3v4M7 12l2-4 4 1 3 3h3M9 8l-2 6"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "bean": '<path d="M10.165 6.598C9.954 7.478 9.64 8.36 9 9c-.64.64-1.521.954-2.402 1.165A6 6 0 0 0 8 22c7.732 0 14-6.268 14-14a6 6 0 0 0-11.835-1.402Z"/><path d="M5.341 10.62a4 4 0 1 0 5.279-5.28"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2zM22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
}

PINK, PURPLE, BLUE, GREEN, ORANGE, TEAL, RED = "#e0457b", "#6a3fd6", "#2f7fe0", "#2fa45a", "#f08c1c", "#14a3a8", "#d94040"


def icon(name, small=True):
    cls = "f-icon sm" if small else "f-icon"
    return (f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg></span>')


def icon_list(items):
    """(icon, color, title, text) per item."""
    return '<ul class="icon-list">' + "".join(
        f'<li style="--c:{c}">{icon(i)}<div><span class="il-title">{t}</span>{x}</div></li>' for i, c, t, x in items) + "</ul>"


def block(ic, color, kicker, title, body):
    return (f'<div class="habit" style="--c:{color}"><div class="h-head">{icon(ic, False)}<div><p class="h-num">{kicker}</p>'
            f'<h2>{title}</h2></div></div>{body}</div>')


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, rows, cls="g-table"):
    return (f'<div class="g-scroll"><table class="{cls}"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def in_short(points):
    return '<div class="g-short"><p class="h-num">In short</p>' + ul(points) + "</div>"


def call_card(text):
    return f'<div class="g-call">{icon("alert")}<div>{text}</div></div>'


def printable_card(pdf, title, desc, alt):
    return (f'<div class="card printable g-print"><p class="h-num">Free printable</p>'
            f'<a href="../assets/printables/{pdf}.pdf"><picture><source srcset="../assets/printables/{pdf}-preview.webp" type="image/webp">'
            f'<img src="../assets/printables/{pdf}-preview.jpg" alt="{alt}" width="600" height="776" loading="lazy"></picture></a>'
            f'<h3>{title}</h3><p>{desc}</p><a class="btn secondary" href="../assets/printables/{pdf}.pdf" download>Download PDF</a></div>')


SHARE = ('<p class="note g-share">Found this helpful? Share the link with someone who asked. '
         'Nobody has to install anything to read it.</p>')


def guide(slug, title, desc, h1, lead, side, sections, campaign, keys, faq=(), app=""):
    """keys: the source keys this page cites, in the order they first appear."""
    nums = {k: i for i, k in enumerate(keys, 1)}

    def cite(*ks):
        return "<sup>" + ",".join(f'<a href="#src-{nums[k]}" aria-label="Source {nums[k]}">{nums[k]}</a>' for k in ks) + "</sup>"

    secs = "".join((f"<h2>{h}</h2>" if h else "") + (b(cite) if callable(b) else b) for h, b in sections)
    sources = '<h2>Sources</h2><ol class="sources">' + "".join(
        f'<li id="src-{i}">{SRC[k][0]} <a href="{SRC[k][1]}" rel="noopener">{SRC[k][1].split("//")[1].split("/")[0]}</a></li>'
        for i, k in enumerate(keys, 1)) + "</ol>"
    faq_html = ld = ""
    if faq:
        faq_html = "<h2>Questions people ask</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
        }) + "</script>\n"
    app_html = (f'<h2>Keep track with Nexdose</h2>{app}<p><a class="btn" href="{store_link(campaign)}">Get Nexdose free</a></p>'
                '<p class="note">Free for iPhone, with an Apple Watch app. No account, no ads, no subscription. '
                "Nexdose is a tracking tool. It doesn't tell you what to eat, how to inject or what dose to take.</p>") if app else ""
    body = f'''
<section><div class="wrap landing guide">
<div class="l-head">
<p class="g-eyebrow"><a href="../glp-1-guides/">GLP-1 guides</a></p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div>
<div class="l-shot">{side}</div>
<div class="l-body prose">
{secs}
{faq_html}
{app_html}
{sources}
<p class="note">This page shares general information from published sources. It isn't medical advice, and it doesn't replace your care team. Talk with them before you change how you take your medicine, eat or exercise. Last reviewed December 2026.</p>
{SHARE}
</div>
</div></section>

{more_from(slug)}
'''
    write(slug.rstrip("/"), render(slug, title, desc, body, ld))


# ================================================================ 1. Injection site lumps
guide("injection-site-lumps/",
      "Lumps at Injection Sites (Lipohypertrophy): How Rotating Sites Helps | Nexdose",
      "Getting lumps where you inject? Lipohypertrophy explained in plain language: what it is, how to check your sites, and how rotating injection sites helps prevent it. Free printable chart.",
      "Lumps where you inject? Here's how rotating sites helps",
      "If you give yourself a shot every week, using the same spot over and over can leave a firm or rubbery lump under the skin. It has a long name, lipohypertrophy, and a simple habit that helps prevent it: rotating your sites.",
      printable_card("nexdose-site-rotation-chart", "Site rotation chart",
                     "A body outline with 12 numbered sites and boxes to write the date each time you use one.",
                     "Preview of the Nexdose site rotation chart: a body outline with 12 numbered injection sites and date boxes"),
      [("", lambda c: in_short([
          f"Lipohypertrophy is a lump of fatty tissue under the skin caused by repeated injections in the same place.{c('cc')}",
          f"Use a different spot each time, at least a finger-width from the last one, and spread your shots across areas.{c('cc', 'hs')}",
          f"Check your sites before each shot, and steer clear of any lumpy, hard or tender spot.{c('cc')}",
          "Found a lump? Stop using that area and show it to your care team.",
      ])),
       ("What is lipohypertrophy?", lambda c:
        f"<p>Cleveland Clinic describes lipohypertrophy as &ldquo;a lump of fatty tissue under your skin caused by repeated injections in the same place.&rdquo; The area may feel lumpy, firm or rubbery, and it can be a little numb.{c('cc')}</p>"
        f"<p>Most of the research comes from insulin, where it's the most common skin problem at injection sites.{c('hs')} The cause is the same for any medicine you inject under the skin, though: the same patch of skin, used again and again. Your GLP-1 medicine's own instructions say to use a different site for each injection.{c('mlp')}</p>"),
       ("Why it's worth avoiding", lambda c:
        f"<p>Besides the lump itself, studies in insulin users found that medicine injected into lumpy tissue can be absorbed more slowly or less predictably than usual.{c('cc', 'hs')} Healthy skin is the reliable choice, so it makes sense to keep your sites healthy.</p>"),
       ("How to rotate your sites", lambda c: icon_list([
           ("rotate", PURPLE, "Change spots every time",
            f"Use a different spot for each shot, at least a finger-width (about 1 cm) from the last one.{c('cc', 'hs')}"),
           ("calendar", BLUE, "Follow a pattern",
            f"Guidance for people who inject often suggests dividing each area into sections and moving through them in the same direction, so you don't double back.{c('hs')} With a weekly shot, that can be as simple as belly, thigh, then arm, alternating left and right."),
           ("hand", ORANGE, "Look and feel first",
            f"Before each shot, look at and gently feel the spot. Skip anywhere that's lumpy, hard, bruised, scarred or tender.{c('cc')}"),
           ("needle", TEAL, "Use a new needle each time",
            f"If your pen or syringe uses needles you attach, use a fresh one for every shot. Reusing needles is linked to lipohypertrophy.{c('cc', 'hs')} Follow the instructions that came with your pen."),
           ("note", PINK, "Write it down",
            f"It's hard to remember where last week's shot went. Cleveland Clinic suggests keeping track of your sites with a chart or an app.{c('cc')} The free printable chart on this page has 12 numbered sites."),
       ])),
       ("Which areas can I use?", lambda c:
        f"<p>The instructions for weekly GLP-1 pens name the stomach area, the thigh and the upper arm.{c('mlp')} Your medicine's own instructions and your care team have the final word on which areas suit you, so check with them before you add a new area.</p>"),
       ("What if I already have a lump?", lambda c:
        f"<p>Stop injecting into that area and show it to your care team. Cleveland Clinic says lipohypertrophy can heal, often over months, and suggests avoiding the affected area for at least two to three months. It can come back if the same spots keep getting used.{c('cc')}</p>"
        + call_card("A lump that's red, hot, painful or growing, or a site that looks infected, is a reason to contact your care team promptly.")),
       ],
      "web-lumps",
      ["cc", "hs", "mlp"],
      faq=[("Can a GLP-1 shot cause lumps?", "Repeated injections in the same place can cause lipohypertrophy, a lump of fatty tissue under the skin. It's best known from insulin, but rotating sites is the standard advice for any injection under the skin. A lump can also have other causes, so show any new lump to your care team."),
           ("How far apart should injection sites be?", "Cleveland Clinic and injection technique guidance suggest at least a finger-width (about 1 cm) from your last spot, and spreading shots across different areas. Follow the instructions that came with your medicine."),
           ("Does lipohypertrophy go away?", "It can heal, often over months, if you stop injecting into that area. Cleveland Clinic suggests avoiding it for at least two to three months. Your care team can check it."),
           ("How do I remember where I injected last?", "Use a chart, like the free printable on this page, or an app. Nexdose keeps a body map of every site you've used and suggests where to go next.")],
      app=f'<p>Nexdose keeps a body map of every site you\'ve used, shows where your last shot went, and suggests a site for your next one, so rotating takes no thought. <a href="../injection-site-rotation/">How site rotation works in Nexdose</a></p>')


# ================================================================ 2. Getting started
guide("getting-started-on-glp-1/",
      "Getting Started on a GLP-1: A Checklist for Your First Weeks | Nexdose",
      "Just prescribed a GLP-1? A plain-language checklist for your first weeks: questions to ask your care team, picking a shot day, eating and drinking habits, and keeping track. Free printable.",
      "Getting started on a GLP-1: your first-weeks checklist",
      "Just got your first prescription? It's normal to have a lot of questions. This checklist pulls together what published guidance says to think about before and during your first weeks, so you can go into it prepared.",
      printable_card("nexdose-getting-started-checklist", "Getting started checklist",
                     "One page: questions for your care team, a shot-day plan, and your starting point.",
                     "Preview of the Nexdose getting started checklist with tick boxes and a question list"),
      [("", lambda c: in_short([
          "Read your Medication Guide and pen instructions, and bring your questions to your care team.",
          "Pick one shot day and time, and set a reminder.",
          f"Eat smaller meals, slowly, and stop when you're full. Put protein first and keep sipping fluids.{c('gi', 'adv')}",
          "Write down your starting point, so you can see change later in more ways than the scale.",
      ])),
       ("", lambda c: block("book", PURPLE, "Step 1", "Before your first shot",
        f"<p>Your pharmacy gives you a Medication Guide with your medicine. Read it carefully, along with the instructions for your pen, and ask your doctor or pharmacist about anything that isn't clear.{c('mlp')} A joint advisory from four obesity and nutrition societies says people should be screened before starting, and that side effects should be explained in detail up front.{c('adv')}</p>"
        "<p><strong>Questions worth asking your care team:</strong></p>" + ul([
            "Which day and time should I take it, and what should I do if I miss a dose?",
            "How should I store my pens or vials, at home and when I travel?",
            "How will my dose change over the coming months?",
            "Which side effects are common, and which ones mean I should call you?",
            "Do any of my other medicines or supplements need to change?",
            "How much protein and fluid should I aim for each day?",
            "Should I start or change any exercise?",
            "When is my next check-in?",
        ]))),
       ("", lambda c: block("calendar", BLUE, "Step 2", "Pick your shot day",
        "<p>A weekly shot is easy to forget, because a week is a long time. Choose one day and time that fits your life, such as Sunday morning, and set a reminder. If your plan changes, your care team's instructions and your Medication Guide tell you what to do about a missed or late dose.</p>")),
       ("", lambda c: block("scale", TEAL, "Step 3", "Write down your starting point",
        "<p>Before your first shot, write down your weight and your waist measurement, and take a photo if you'd like one. Later on, when the scale is slow some weeks, you'll be glad you can compare more than one number. Add how you feel, how you sleep and how your clothes fit.</p>")),
       ("", lambda c: block("cart", ORANGE, "Step 4", "Stock your kitchen",
        f"<p>Many people find they get full on much less food. When every meal is smaller, the joint advisory notes that getting enough protein matters, to help protect muscle.{c('adv')} Fill the fridge with easy protein foods, a few bland, low-fat options for days your stomach is unsettled, and something you like to drink. See <a href=\"../protein-and-fiber-foods/\">protein and fiber foods</a> for a shopping list.</p>")),
       ("", lambda c: block("heart", PINK, "Step 5", "Go easy in the first weeks",
        f"<p>Stomach side effects such as nausea, constipation or diarrhea are the most common side effects of GLP-1 medicines, and they're often worst early on and after a dose increase.{c('gi')} Published tips include:</p>" + ul([
            f"Eat slowly, in smaller portions, and stop when you feel full.{c('gi')}",
            f"Choose bland, low-fat foods if you feel queasy, and avoid lying down right after eating.{c('gi')}",
            f"Sip fluids through the day. Dehydration is a risk if you're vomiting or have diarrhea.{c('adv')}",
            f"Go easy on alcohol, which may make nausea and reflux worse.{c('adv')}",
        ]) + '<p>More in <a href="../glp-1-stomach-tips/">stomach comfort tips</a>.</p>')),
       ("", lambda c: block("strength", GREEN, "Step 6", "Keep moving",
        f"<p>The joint advisory recommends resistance training to help preserve muscle during treatment.{c('adv')} For adults in general, the CDC suggests at least 150 minutes a week of moderate activity, like brisk walking, and 2 days of muscle-strengthening activity.{c('cdc')} Ask your care team what's right for you, especially if you're new to exercise. More in <a href=\"../keep-muscle-on-glp-1/\">how to keep muscle on a GLP-1</a>.</p>")),
       ("", lambda c: block("rotate", PURPLE, "Step 7", "Rotate your sites",
        f"<p>Use a different site for each injection.{c('mlp')} It helps avoid lumps under the skin. See <a href=\"../injection-site-lumps/\">lumps at injection sites</a> for how.</p>")),
       ("", lambda c: block("box", BLUE, "Step 8", "Plan your refills",
        "<p>Note how many doses are in each pen or vial and when you'll run out. Shipping or pharmacy delays happen, so put a reorder reminder on your calendar a week or two ahead.</p>")),
       ("When to call your care team", lambda c: call_card(
           f"Your Medication Guide lists serious side effects to watch for. Call your care team if you can't keep fluids down, if vomiting or diarrhea won't stop, if you have severe stomach pain that won't go away, or if anything worries you.{c('mlp')} In an emergency, call 911.")),
       ],
      "web-start",
      ["gi", "adv", "mlp", "cdc"],
      faq=[("What should I ask my doctor before starting a GLP-1?", "Good questions include: what to do if you miss a dose, how to store your medicine, how your dose will change, which side effects are common and which mean you should call, whether other medicines need to change, and how much protein and fluid to aim for."),
           ("What should I eat when I start a GLP-1?", "Published tips suggest smaller meals, eaten slowly, stopping when you're full, protein first, and bland, low-fat foods if you feel queasy. Your care team or a registered dietitian can help you plan meals for your needs."),
           ("How do I remember a weekly shot?", "Pick one day and time and set a reminder. An app like Nexdose puts each shot on a calendar and reminds you on shot day.")],
      app="<p>Nexdose puts your shot day on a calendar and reminds you when it's time. Log each shot in one tap, track your weight and waist against your own starting point, note how you feel after each dose, and keep track of what's left in each pen or vial.</p>")


# ================================================================ 3. Stomach comfort
guide("glp-1-stomach-tips/",
      "GLP-1 Stomach Side Effects: Tips for Nausea, Constipation, Diarrhea and Bloating | Nexdose",
      "Nausea, constipation, diarrhea, bloating or gas on a GLP-1? Everyday comfort tips from published expert recommendations, and when to call your care team. Free printable tip sheet.",
      "Stomach comfort on a GLP-1: tips for nausea, constipation, bloating and more",
      "Stomach side effects are the most common complaint on GLP-1 medicines, and they tend to show up early and after a dose increase. Here are the everyday habits that published expert recommendations point to, one symptom at a time.",
      printable_card("nexdose-stomach-comfort-tips", "Stomach comfort tip sheet",
                     "All the tips on one page, for the fridge or your bag.",
                     "Preview of the Nexdose stomach comfort tip sheet with tips for nausea, constipation, diarrhea and bloating"),
      [("", lambda c: in_short([
          f"Stomach side effects are the most common side effects of GLP-1 medicines.{c('gi')}",
          f"Smaller meals, eaten slowly, and stopping when you're full help across the board.{c('gi')}",
          f"Fluids matter, especially with vomiting or diarrhea.{c('adv')}",
          "If symptoms are severe or don't settle, call your care team. They have other options.",
      ])),
       ("Habits that help with everything", lambda c: icon_list([
           ("slow", PURPLE, "Small and slow", f"Eat slowly, in smaller portions, and stop when you feel full. Eat when you're truly hungry.{c('gi')}"),
           ("protein", PINK, "Smaller, more frequent meals", f"A small breakfast, then small meals every 3 to 4 hours, while drinking enough fluids, is one approach the joint advisory describes.{c('adv')}"),
           ("water", BLUE, "Sip all day", f"Small sips of water or other clear drinks through the day. Dehydration from vomiting or diarrhea can be serious.{c('adv')}"),
           ("note", TEAL, "Keep a food diary", f"Write down what you ate and how you felt, to spot the foods or meal times that set you off.{c('gi')}"),
       ])),
       ("", lambda c: block("nausea", GREEN, "Symptom", "Nausea",
        ul([
            f"Choose bland, low-fat, easy-to-digest foods. Rich, greasy, spicy or very sweet foods are common triggers.{c('gi')}",
            f"Avoid strong smells, and don't lie down right after eating.{c('gi')}",
            f"If drinking with meals makes it worse, drink 30 to 60 minutes before or after eating instead.{c('gi')}",
            f"Ginger or peppermint tea may help some people.{c('adv')}",
            f"Go easy on alcohol, which may make nausea and reflux worse.{c('adv')}",
            f"Large meals make vomiting more likely.{c('adv')} If you are vomiting, eat smaller amounts more often, take extra care to stay hydrated, and tell your care team if it doesn't stop.{c('gi')}",
        ]))),
       ("", lambda c: block("leaf", ORANGE, "Symptom", "Constipation",
        ul([
            f"Drink plenty of water or other sugar-free drinks.{c('gi')}",
            f"Add fiber from food gradually, for example dried fruit such as prunes, beans, vegetables and whole grains.{c('adv')} Going too fast can cause gas.",
            f"Move your body. Even a walk helps.{c('gi')}",
            f"If food and fluids aren't enough, ask your care team about other options.{c('adv')}",
        ]) + '<p>See <a href="../protein-and-fiber-foods/">protein and fiber foods</a> for a list of fiber-rich foods.</p>')),
       ("", lambda c: block("water", BLUE, "Symptom", "Diarrhea",
        ul([
            f"Drink plenty of fluids to replace what you lose.{c('gi', 'adv')}",
            f"For a few days, cut back on high-fiber foods like whole grains, nuts, seeds, beans, cabbage, onions and fruit with skin, and choose simple foods like broth, rice, carrots and very ripe peeled fruit.{c('gi')}",
            f"Avoid large or high-fat meals.{c('adv')}",
            f"Limit dairy, coffee, alcohol and soda, and watch for sugar alcohols (sorbitol, xylitol, maltitol and others ending in &ldquo;-ol&rdquo;) in sugar-free candy, gum and protein bars.{c('gi')}",
        ]))),
       ("", lambda c: block("wind", PINK, "Symptom", "Bloating, gas and burping",
        f"<p>There's less published research on gas and bloating than on other GI side effects.{c('gi')} The same everyday habits are a sensible place to start:</p>"
        + ul([
            "Eat slowly and take smaller bites, so you swallow less air.",
            "Go easy on fizzy drinks and drinking through a straw.",
            f"Watch for sugar alcohols in sugar-free and &ldquo;keto&rdquo; products.{c('gi')}",
            "Add fiber slowly, with plenty of fluid.",
            "Use a food diary to find your own trigger foods.",
        ]))),
       ("From Russ, maker of Nexdose",
        '<div class="maker"><p>When I eat a lot of carbs, sugar, bread, pasta or pizza, I get bloated and crampy, and end up with diarrhea or constipation. '
        "Meals built around good protein don't do that to me. That's my own experience, not advice: everyone's triggers are different, which is why a food diary helps.</p>"
        '<p class="note">Russ &middot; <a href="../about/">About</a></p></div>'),
       ("When to call your care team", lambda c: call_card(
           f"Call if you can't keep fluids down, if vomiting or diarrhea won't stop, if you notice signs of dehydration like dizziness or very little urine, or if you have severe stomach pain that won't go away, with or without vomiting. Your Medication Guide lists the serious side effects to watch for.{c('mlp', 'adv')} In an emergency, call 911.")),
       ],
      "web-stomach",
      ["gi", "adv", "mlp"],
      faq=[("How do I stop nausea on a GLP-1?", "Published recommendations suggest smaller meals eaten slowly, stopping when you're full, bland low-fat foods, avoiding strong smells, not lying down after eating, and sipping fluids between meals. Ginger or peppermint tea may help some people. If nausea is severe or doesn't settle, call your care team."),
           ("What helps constipation on a GLP-1?", "Plenty of water or other sugar-free drinks, adding fiber from food gradually, and staying active. If that isn't enough, your care team can suggest other options."),
           ("Why am I so bloated on a GLP-1?", "GLP-1 medicines slow how fast your stomach empties, and stomach side effects are common. Eating slowly, smaller meals, fewer fizzy drinks, watching sugar alcohols and a food diary are reasonable first steps. Tell your care team if it's painful or doesn't go away."),
           ("Do stomach side effects go away?", "For many people they're worst in the first weeks and after a dose increase. Everyone is different, so keep your care team in the loop about how you feel.")],
      app="<p>Nexdose lets you add a note and tap symptoms after each dose, so you can spot patterns, like the day after a dose increase, and show your care team a clear record. Daily check-ins for Water, Protein and Move help keep the basics on track.</p>")


# ================================================================ 4. Protein and fiber
PROTEIN_ROWS = [
    ("Chicken breast, cooked", "3 oz", "26 g"), ("Lean ground beef (93%), cooked", "3 oz", "22 g"),
    ("Salmon, cooked", "3 oz", "22 g"), ("Tuna, canned in water", "3 oz", "20 g"),
    ("Shrimp, cooked", "3 oz", "20 g"), ("Greek yogurt, plain nonfat", "6 oz", "17 g"),
    ("Cottage cheese, low-fat", "&frac12; cup", "12 to 14 g"), ("Beef jerky", "1 oz", "9 g"),
    ("Milk", "1 cup", "8 g"), ("Pumpkin seeds (pepitas)", "1 oz", "8 g"),
    ("Peanut butter", "2 Tbsp", "7 g"), ("Egg", "1 large", "6 g"),
]
FIBER_ROWS = [
    ("Navy beans, cooked", "&frac12; cup", "9.6 g"), ("Green peas, cooked", "1 cup", "8.8 g"),
    ("Raspberries", "1 cup", "8.0 g"), ("Lentils, cooked", "&frac12; cup", "7.8 g"),
    ("Black or pinto beans, cooked", "&frac12; cup", "7.5 to 7.7 g"), ("Brussels sprouts, cooked", "1 cup", "6.4 g"),
    ("Chickpeas, cooked", "&frac12; cup", "6.3 g"), ("Sweet potato, cooked", "1 cup", "6.3 g"),
    ("Popcorn", "3 cups", "5.8 g"), ("Pear", "1 medium", "5.5 g"),
    ("Broccoli, cooked", "1 cup", "5.2 g"), ("Avocado", "&frac12; cup", "5.0 g"),
    ("Apple, with skin", "1 medium", "4.8 g"), ("Chia seeds", "1 Tbsp", "4.1 g"),
]
BOTH_ROWS = [
    ("Lentils, cooked", "&frac12; cup", "9 g", "7.8 g"), ("Green peas, cooked", "1 cup", "9 g", "8.8 g"),
    ("Edamame, shelled", "&frac12; cup", "9 g", "4.1 g"), ("Black beans, cooked", "&frac12; cup", "8 g", "7.5 g"),
    ("Quinoa, cooked", "1 cup", "8 g", "5 g"), ("Chickpeas, cooked", "&frac12; cup", "7 g", "6.3 g"),
    ("Almonds", "1 oz", "6 g", "3.5 g"), ("Chia seeds", "1 Tbsp", "2 g", "4.1 g"),
]
COMBOS = [
    ("Greek yogurt bowl", "Plain Greek yogurt with raspberries and a spoon of chia seeds."),
    ("Bean and egg tortilla", "Scrambled eggs with black beans and salsa in a tortilla."),
    ("Lentil soup", "A bowl of lentil soup with a side of cottage cheese."),
    ("Chicken plate", "Chicken breast with broccoli and a scoop of quinoa."),
    ("Snack plate", "Edamame, a handful of almonds, or a pear with cottage cheese."),
    ("Protein smoothie", 'One of the <a href="../protein-smoothie-recipes/">Russipes</a>, with a spoon of chia or a few raspberries blended in.'),
]

guide("protein-and-fiber-foods/",
      "Protein and Fiber Foods for GLP-1 Users: A Shopping List | Nexdose",
      "Eating less on a GLP-1? Good protein and fiber sources with grams per portion from USDA data, foods that bring both, easy combos, and how to add fiber without the bloat. Free printable list.",
      "Protein and fiber: what to put on your plate",
      "When a GLP-1 turns down your appetite, every bite has more work to do. Protein helps protect muscle, and fiber helps keep things moving. Here are good sources of each, with numbers from USDA data, and the foods that bring both.",
      printable_card("nexdose-protein-fiber-list", "Protein and fiber shopping list",
                     "Both food lists with grams per portion, and tick boxes for the store.",
                     "Preview of the Nexdose protein and fiber shopping list with two columns of foods"),
      [("", lambda c: in_short([
          f"The 2025-2030 Dietary Guidelines suggest adults aim for 1.2 to 1.6 grams of protein per kilogram of body weight a day.{c('dga')} Your care team can help you set your own number.",
          f"The Daily Value for fiber on food labels is 28 grams a day.{c('fda')}",
          "Beans, lentils, peas, edamame and quinoa bring both, which helps when meals are small.",
          f"Add fiber slowly and drink plenty, especially if you're constipated.{c('adv')}",
      ])),
       ("Why protein matters on a GLP-1", lambda c:
        f"<p>When you lose weight, some of what you lose is lean mass, including muscle. A joint advisory from four obesity and nutrition societies notes that low protein intake from reduced appetite may contribute to muscle loss, and it lists preserving muscle among its priorities.{c('adv')} The 2025-2030 Dietary Guidelines suggest 1.2 to 1.6 g of protein per kilogram of body weight a day for adults, from both animal and plant foods, at every meal.{c('dga')} How much is right for you depends on your body and your health, so ask your care team or a registered dietitian.</p>"
        '<p>More on the why in <a href="../keep-muscle-on-glp-1/">how to keep muscle on a GLP-1</a>.</p>'),
       ("Good protein sources", lambda c:
        table(["Food", "Portion", "Protein"], PROTEIN_ROWS)
        + f'<p class="note">Rounded values from USDA FoodData Central.{c("fdc")} Brands vary, so check the label. Protein powders and shakes vary a lot by brand.</p>'),
       ("Why fiber matters", lambda c:
        f"<p>Constipation is common on GLP-1 medicines, and the joint advisory encourages fiber from foods, added gradually, with enough fluids.{c('adv')} The Daily Value for fiber used on food labels is 28 grams a day.{c('fda')} Most of us eat a lot less than that, so there's usually room to add some.</p>"),
       ("Good fiber sources", lambda c:
        table(["Food", "Portion", "Fiber"], FIBER_ROWS)
        + f'<p class="note">From the Dietary Guidelines food sources of dietary fiber, based on USDA data.{c("fib")}</p>'),
       ("Two for one: foods with protein and fiber", lambda c:
        "<p>When you can only eat a few bites, these foods bring both at once.</p>"
        + table(["Food", "Portion", "Protein", "Fiber"], BOTH_ROWS)
        + f'<p class="note">Rounded, from USDA FoodData Central and the Dietary Guidelines fiber list.{c("fdc", "fib")}</p>'),
       ("Easy combos", lambda c: icon_list([("protein", [PINK, ORANGE, GREEN, PURPLE, TEAL, BLUE][i], t, x) for i, (t, x) in enumerate(COMBOS)])),
       ("Add fiber without the bloat", lambda c: ul([
           f"<strong>Go slowly.</strong> Add a little at a time over a few weeks. The joint advisory recommends a gradual increase.{c('adv')}",
           f"<strong>Drink more as you add more.</strong> Fiber works best with enough fluid.{c('adv')}",
           f"<strong>Having diarrhea?</strong> Expert recommendations suggest cutting back on high-fiber foods for a few days until it settles.{c('gi')}",
           f"<strong>First days on a new dose?</strong> The joint advisory notes that avoiding fatty or high-fiber foods for the first few days can help some people with stomach symptoms.{c('adv')}",
           '<strong>Not sure?</strong> A registered dietitian can build a plan around your foods. See also <a href="../glp-1-stomach-tips/">stomach comfort tips</a>.',
       ])),
       ("From Russ, maker of Nexdose",
        '<div class="maker"><p>I try to get most of my protein from food, not supplements, whenever I can: fish, poultry, lean beef and pork, eggs, cottage cheese, Greek yogurt, and beans of all kinds. A homemade shake on top of normal food is what makes my protein goal doable. '
        'My full list is on the <a href="../keep-muscle-on-glp-1/">keep-muscle page</a>, and my 12 favorite shakes are on the <a href="../protein-smoothie-recipes/">Russipes page</a>.</p>'
        '<p class="note">Russ &middot; <a href="../about/">About</a></p></div>'),
       ],
      "web-foods",
      ["dga", "fda", "adv", "fdc", "fib", "gi"],
      faq=[("What are the best high-protein foods on a GLP-1?", "Lean meats, poultry, fish, eggs, Greek yogurt, cottage cheese, beans, lentils, edamame and nuts are all good sources. When meals are small, foods that are high in protein for their size, like chicken breast, fish and Greek yogurt, help you get more from each bite."),
           ("How much fiber should I eat?", "The Daily Value used on food labels is 28 grams a day. Add fiber gradually and drink enough fluid. Your care team can tell you what's right for you."),
           ("Which foods have both protein and fiber?", "Lentils, beans, green peas, edamame, chickpeas, quinoa, almonds and chia seeds all bring both."),
           ("Should I take a fiber supplement?", "The joint advisory encourages fiber from foods first, and says supplements may help if diet isn't enough. Ask your care team before you start one.")],
      app="<p>Nexdose doesn't count grams or calories. Daily check-ins let you tap Protein, Water and Move once a day and watch your week fill in, with badges along the way. It also logs your shots, weigh-ins and progress photos.</p>")


# ================================================================ 5. Plateau
guide("glp-1-weight-loss-plateau/",
      "Weight Loss Plateau on a GLP-1? What's Normal and What to Check | Nexdose",
      "Scale stuck on a GLP-1? Why weight loss slows over time, how to tell a real plateau from normal ups and downs, a checklist of everyday basics, and what to ask your care team. Free printable.",
      "Stuck on a plateau? What's normal and what to check",
      "Your weight was dropping, and now the scale hasn't moved in weeks. It's frustrating, and it's also common. Here's what published guidance says about why weight loss slows, what to check first, and when to bring in your care team.",
      printable_card("nexdose-plateau-checklist", "Plateau check-in sheet",
                     "A basics checklist plus a 6-week log for weight, waist and habits.",
                     "Preview of the Nexdose plateau check-in sheet with a checklist and a six-week table"),
      [("", lambda c: in_short([
          f"Weight loss is usually fastest in the first 6 months and slows after that.{c('adv')}",
          f"A plateau isn't a sign the medicine has failed.{c('hm')}",
          "Look at your trend over several weeks, and at more than the scale.",
          f"Check the basics: shots on schedule, protein, strength training and daily movement.{c('mayo', 'adv')}",
          "Talk with your care team before you change anything about your medicine.",
      ])),
       ("Slowing down is expected", lambda c:
        f"<p>The joint advisory from four obesity and nutrition societies notes that weight reduction is generally more rapid during the first 6 months and slows after that, with weight leveling off at around 18 months.{c('adv')} Mayo Clinic explains that as you lose weight, your body burns fewer calories than it did, and when the calories you burn equal the calories you eat, you reach a plateau.{c('mayo')}</p>"
        f"<p>A Houston Methodist obesity medicine specialist puts it simply: a plateau &ldquo;doesn't always mean the medication has failed.&rdquo;{c('hm')}</p>"),
       ("Is it really a plateau?", lambda c:
        "<p>Day-to-day weight bounces around with water, salt, hormones and when you last ate. Weigh at the same time of day, and look at your trend over several weeks, not one morning. The specialist quoted above describes a plateau as a month without losing anything after steady loss.{c}</p>".format(c=c('hm'))
        + "<p>And look beyond the scale. Your waist measurement, how your clothes fit, how strong you feel and your progress photos can keep changing even when your weight doesn't.</p>"),
       ("Check the basics", lambda c: icon_list([
           ("calendar", PURPLE, "Shots on schedule", "Late or missed doses add up. Look back at the last month: did each shot happen on the right day?"),
           ("protein", PINK, "Portions and snacks", f"Mayo Clinic suggests making sure you haven't loosened the rules: portions, snacks and processed foods can creep back in without you noticing.{c('mayo')}"),
           ("protein", ORANGE, "Protein first", f'Getting enough protein helps protect muscle while you lose weight.{c("adv")} See <a href="../protein-and-fiber-foods/">protein and fiber foods</a>.'),
           ("strength", GREEN, "Strength training", f"Building muscle with exercises like weightlifting can help you burn more calories, Mayo Clinic says.{c('mayo')} The joint advisory also recommends resistance training to help preserve muscle.{c('adv')}"),
           ("walk", BLUE, "Move more through the day", f"Walking more, yardwork and cleaning all count. Any physical activity helps you burn more calories.{c('mayo')}"),
           ("water", TEAL, "Fluids", f"Drinking enough is part of the routine, and it helps with constipation too.{c('adv')}"),
       ])),
       ("Talk with your care team", lambda c:
        f"<p>If you've checked the basics and your weight still hasn't moved for a while, bring your notes to your care team. They can look at your whole plan, and some people's plans change over time, which is their call to make with you.{c('hm')} Please don't change your dose or how often you take it on your own.</p>"
        f"<p>Mayo Clinic adds that it may be worth looking at your goal again: you may already have improved your health a lot.{c('mayo')}</p>"),
       ("Keep going", lambda c:
        f"<p>The worst move is giving up the habits that got you here. Mayo Clinic's advice is not to go back to your old eating and exercise habits.{c('mayo')} Keep logging, keep moving, and give it time.</p>"),
       ],
      "web-plateau",
      ["adv", "hm", "mayo"],
      faq=[("Why did my weight loss stop on a GLP-1?", "Weight loss usually slows over time. As you lose weight, your body burns fewer calories, and published guidance notes that loss is generally fastest in the first 6 months and levels off later. Check the basics, and talk with your care team if it lasts."),
           ("How long does a GLP-1 plateau last?", "It varies from person to person. Look at your trend over several weeks and at more than the scale, and bring your notes to your care team if your weight hasn't moved in about a month."),
           ("Should I increase my dose if I plateau?", "Only your prescriber can decide that. Don't change your dose or schedule on your own."),
           ("How can I see progress if the scale isn't moving?", "Track your waist, how your clothes fit, your strength and progress photos alongside your weight.")],
      app="<p>Nexdose charts your weight trend over weeks and months, tracks waist and body stats, shows lean mass if you log body fat, and keeps private progress photos for a side-by-side look. Your shot history shows at a glance whether every dose landed on schedule, and Daily check-ins track Protein, Water and Move.</p>")


# ================================================================ Hub
CARDS = [
    ("getting-started-on-glp-1/", "list", PURPLE, "Getting started on a GLP-1", "A checklist for your first weeks, with questions to ask your care team."),
    ("glp-1-stomach-tips/", "nausea", GREEN, "Stomach comfort tips", "Nausea, constipation, diarrhea, bloating and gas, one symptom at a time."),
    ("protein-and-fiber-foods/", "bean", ORANGE, "Protein and fiber foods", "Good sources with grams per portion, and foods that bring both."),
    ("keep-muscle-on-glp-1/", "strength", PINK, "Keeping muscle on a GLP-1", "Protein, strength training and water, explained."),
    ("glp-1-weight-loss-plateau/", "trend", BLUE, "Stuck on a plateau?", "What's normal, what to check, and when to call your care team."),
    ("injection-site-lumps/", "rotate", TEAL, "Lumps at injection sites", "Why rotating sites helps, and how to do it."),
    ("protein-smoothie-recipes/", "protein", RED, "Russipes protein smoothies", "12 homemade shakes with 40+ g protein, plus printable cards."),
    ("printable-shot-log/", "note", PURPLE, "Free printables", "A shot log, a site chart, and every guide's printable sheet."),
]
hub_cards = "".join(
    f'<a class="card feature g-card" style="--c:{c}" href="../{s}">{icon(i, False)}<h3>{t}</h3><p>{d}</p></a>' for s, i, c, t, d in CARDS)
hub_body = f'''
<section class="alt"><div class="wrap">
<h1 class="page-h1">GLP-1 guides</h1>
<p class="lead page-lead">Plain-language guides to the questions people ask most in GLP-1 groups, built on published guidance, with free printables. Share them with anyone who asks.</p>
<div class="grid g-hub">{hub_cards}</div>
<p class="note">These guides share general information and aren't medical advice. Your care team knows your situation best.</p>
</div></section>

<section><div class="wrap prose">
<h2>Keep track of your routine</h2>
<p>Nexdose puts your shot on a calendar, reminds you on shot day, rotates your sites on a body map, and tracks your weight, waist, progress photos and daily check-ins for Water, Protein and Move. Free, private, with no account.</p>
<p><a class="btn" href="{store_link('web-guides')}">Get Nexdose free</a></p>
</div></section>
'''
write("glp-1-guides", render("glp-1-guides/",
      "GLP-1 Guides: Getting Started, Stomach Tips, Protein, Plateaus and More | Nexdose",
      "Free plain-language GLP-1 guides: a getting-started checklist, stomach comfort tips, protein and fiber foods, keeping muscle, plateaus and injection site lumps. Each with a free printable.",
      hub_body))
