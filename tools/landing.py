"""Search landing pages: one page per thing people search for. Text comes from Russ's approved drafts doc."""
from page import render, write, store_link, CHECKINS_LIVE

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
    "protein-smoothie-recipes/": "8 homemade shakes with 40+ g protein.",
}
MAKER_SHARED = ("I've been taking tirzepatide for almost a year, alongside regular exercise and resistance training. "
                "As my routine grew, keeping track of which site I used last, and when each cycle switched on or off, got harder, "
                "so I built Nexdose to handle it for me. I use it every week.")
MAKER_LINE = {
    "ozempic-wegovy-shot-tracker/": "If you're on a weekly pen, it works the same way: log the shot, rotate the site, and get reminded next week.",
    "mounjaro-zepbound-shot-tracker/": "It's the app I use for my own weekly shot.",
    "telehealth-glp-1-tracker/": "Whoever writes your prescription, keeping track is up to you, and that's what Nexdose is for.",
    "glp-1-shot-tracker/": "Every one of my weekly shots is logged in it.",
    "injection-site-rotation/": "The body map is the part I use most: I tap where I injected, and it shows me where to go next.",
    "shot-schedule/": "I set my schedule once and Nexdose reminds me, so I don't have to think about it.",
    "cycle-scheduler/": "Cycling on and off was the part I struggled to keep straight, which is why the cycle scheduler exists.",
}
PLUS = '<a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a>'


def shot(f, alt, w=660, h=1434):
    return (f'<figure class="shot plus-shot"><picture><source srcset="../assets/shots/{f}.webp" type="image/webp">'
            f'<img src="../assets/shots/{f}.jpg" alt="{alt}" width="{w}" height="{h}"></picture></figure>')


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def page(slug, title, desc, h1, intro, img, alt, sections, campaign, note="", faq=None, tm="", top_cta=True, img_size=(660, 1434)):
    btn = f'<a class="btn" href="{store_link(campaign)}">Get Nexdose free</a>'
    head_cta = (f'{btn}\n<p class="note">Free for iPhone, with an Apple Watch app. No account, no ads, no subscription.</p>'
                if top_cta else "")
    secs = "".join((f"<h2>{h}</h2>" if h else "") + b for h, b in sections)
    faq_html = ld = ""
    if faq:
        faq_html = "<h2>Questions</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
        import json
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
        }) + "</script>\n"
    more = "".join(f'<a class="card" href="../{s}" style="text-decoration:none;color:inherit"><h3>{n}</h3><p>{BLURB[s]}</p></a>'
                   for s, n in PAGES if s != slug)
    maker = ""
    if slug in MAKER_LINE:
        maker = (f'<h2>Why I built Nexdose</h2><div class="maker"><p>{MAKER_SHARED} {MAKER_LINE[slug]}</p>'
                 f'<p class="note">Russ, maker of Nexdose &middot; <a href="../about/">About</a></p></div>')
    note_html = f'<p class="note">{note}</p>' if note else ""
    if tm:
        note_html += f'<p class="note">{tm}</p>'
    body = f'''
<section><div class="wrap landing">
<div class="l-head">
<h1>{h1}</h1>
<p class="lead">{intro}</p>
{head_cta}
</div>
<div class="l-shot">{shot(img, alt, *img_size)}</div>
<div class="l-body prose">
{secs}
{maker}
{faq_html}
{note_html}
<p style="margin-top:32px">{btn}</p>
</div>
</div></section>

<section class="alt"><div class="wrap">
<h2>More from Nexdose</h2>
<div class="grid">{more}</div>
</div></section>
'''
    write(slug.rstrip("/"), render(slug, title, desc, body, ld))


page("glp-1-shot-tracker/",
     "GLP-1 Shot Tracker for iPhone: Log Your Weekly Shot | Nexdose",
     "Track your weekly GLP-1 shot in one tap. Nexdose schedules it on a calendar, reminds you on shot day, rotates sites and tracks your weight. Free, private, no account.",
     "Never miss a shot",
     "Let's face it, you're busy and a once-a-week shot is easy to forget. Nexdose puts your GLP-1 shot on a calendar, reminds you on shot day, and logs it in one tap. Next week, you'll know.",
     "calendar-logged", "Nexdose calendar with a weekly shot just logged",
     [("Built around a weekly shot", ul([
         "<strong>Set it once.</strong> Choose Weekly and pick the day and time you inject. Start from your last shot and Nexdose picks up from there.",
         "<strong>Shot-day reminder</strong> at the time you choose.",
         "<strong>Life happens.</strong> Move a single dose to another day, or skip it, and your schedule carries on.",
         "<strong>Log from anywhere:</strong> a single tap in the app, tap a Lock Screen widget, tap your Apple Watch, or tell Siri to do it for you.",
     ])),
      ("Track what changes", ul([
          "<strong>View weight loss, body fat loss and muscle gain</strong> against a goal, with charts from one month to all time.",
          "<strong>Progress photos.</strong> Add one now and then and see a slideshow or a before-and-after. Private behind your app lock, and shared only if you choose.",
          f"<strong>Dose increases.</strong> Plan your steps up once, and Nexdose moves you to the next dose on schedule. {PLUS}",
          f"<strong>Pens and vials.</strong> Know how much is left before you run out. {PLUS}",
          f"<strong>Reports for your provider.</strong> Export your history as a CSV, or as a clean PDF. {PLUS}",
      ])),
      ("Private by design", "<p>No account, no ads, and no tracking. Your data stays on your iPhone, with optional backup to your own iCloud.</p>"),
      ("Works with", '''<p>Semaglutide, tirzepatide and other weekly or daily injections, including brand-name pens like <a href="../ozempic-wegovy-shot-tracker/">Ozempic® and Wegovy®</a> or <a href="../mounjaro-zepbound-shot-tracker/">Mounjaro® and Zepbound®</a>. Nexdose is a tracking tool and doesn't give medical advice. It helps you follow your provider's instructions.</p>'''),
      ],
     "web-glp1",
     faq=[("Is it free?", "Yes. The core tracker is free. Plus is a one-time purchase, not a subscription."),
          ("Does it work for daily injections too?", "Yes: daily, weekly, monthly, every weekday or custom, with up to 3 doses a day.")])

page("injection-site-rotation/",
     "Injection Site Rotation Tracker for iPhone | Nexdose",
     "See every injection site you've used on a body map and know where to go next. Nexdose remembers your sites so you don't have to. Free, private, no account.",
     "Know where to inject next",
     "Left thigh or right? Was that last week or the week before? Nexdose keeps a body map of every site you've used and shows where you went last, so rotating takes no thought.",
     "body-map", "Nexdose body map showing recent injection sites by zone",
     [("How it works", ol([
         "Log a shot, and Nexdose records the site with it.",
         "The body map shows which areas you've used recently.",
         "Your next shot comes with a suggested site. Want a different one? Tap the body picture on that shot and pick it.",
     ])),
      ("Two levels of detail", ul([
          "<strong>Simple map (free):</strong> 12 sites, including the abdomen, thighs and arms.",
          f"<strong>Detailed map:</strong> 72 sites, for people who want finer control. {PLUS}",
      ])),
      ("Several injections? Each keeps its own history", "<p>Every peptide or medicine in Nexdose has its own schedule and its own site history, so you can see where each one went.</p>"),
      ("Don't need it?", "<p>Turn site tracking off for any single peptide, or for the whole app in Settings, and use Nexdose just for scheduling and reminders.</p>"),
      ],
     "web-sites",
     note="Nexdose records the sites you choose. It doesn't give medical advice about where or how to inject. Make sure to follow your provider's guidance.")

page("shot-schedule/",
     "Injection Schedule and Peptide Calendar App for iPhone | Nexdose",
     "Put every injection on one calendar, set it once, and let Nexdose remember. Daily, weekly or custom schedules, reminders, and moves or skips that don't break your plan.",
     "Schedule it once. Nexdose remembers.",
     "Nexdose is a calendar first. Add each peptide or medicine and your preferred schedule, and every dose appears on the right day, now and months ahead, so you won't forget.",
     "calendar", "Nexdose month calendar with four peptides, each with its own color and symbol, and Today's Shots below",
     [("Any schedule", ul([
         "Daily, weekly, monthly, every weekday, or custom",
         "Up to 3 doses a day, each at its own time",
         "Start mid-cycle: pick the day of your first dose and Nexdose works out where you are",
         f'On and off cycles {PLUS}: see <a href="../cycle-scheduler/">cycle scheduling</a>',
     ])),
      ("Your whole routine in one view", "<p>Several peptides? Each gets its own color and symbol on the calendar, so a busy week reads at a glance. Today's Shots lists what's due now, with the site for each.</p>"),
      ("Reminders that follow your plan", "<p>Get a notification at each dose time. Move one dose or skip it, and only that dose changes. The rest of your schedule stays put.</p>"),
      (f"Plans that change on schedule {PLUS}", ul([
          "<strong>Dose increases:</strong> plan your steps once and Nexdose moves you up on the right date.",
          "<strong>Supply:</strong> Nexdose counts down your pens and vials as you log, so you know when to reorder.",
      ])),
      ("See it anywhere", "<p>Widgets on your Home Screen and Lock Screen, an Apple Watch app and complication, and Siri.</p>"),
      ],
     "web-schedule",
     faq=[
         ("How do I remember my weekly injection schedule?",
          "Set the schedule once in Nexdose, for example every Monday at 8:00 AM. Each dose appears on the calendar, Today's Shots shows your next dose, and a reminder arrives at dose time. If you move or skip a dose, only that one changes."),
         ("Is Nexdose a dosing calendar?",
          "Yes. Every dose you schedule shows on a month calendar, months ahead, with a color and symbol for each peptide or medicine, and a mark once it's logged."),
         ("Where do I see my next dose?",
          "On the Today screen, which also shows the site to use, and on the Home Screen and Lock Screen widgets and your Apple Watch."),
         ("Does it cost anything?",
          "Scheduling, reminders and logging are free, with no account and no ads. Plus is a one-time upgrade for cycles, dose increases and supply tracking."),
     ])

page("cycle-scheduler/",
     "Peptide Cycle Tracker: Schedule On and Off Cycles | Nexdose",
     "Set your on and off cycles once, such as 8 weeks on and 4 weeks off, and Nexdose follows them on your calendar. No more counting weeks in your head.",
     "Cycles that run themselves",
     "Many protocols call for cycling off. Keeping track of when to stop, and when to start again, is a hassle, and harder still with several peptides on different cycles. Nexdose does the counting.",
     "cycle", "Nexdose schedule screen set to every weekday at 10 PM, for 8 weeks, then a 4 week break, repeating",
     [("Set it once", "<p>It works like a repeating event in your calendar app, all on one screen:</p>" + ol([
         "Choose how often: weekly, daily, or every weekday (Monday to Friday), with up to 3 doses a day.",
         "Set how long you're on, for example <strong>For 8 weeks</strong>.",
         "Turn on <strong>Then take a break</strong> and choose how long, for example <strong>4 weeks</strong>.",
         "Nexdose shows &ldquo;8 weeks on, 4 weeks off, then it starts again&rdquo; and keeps going until you change it.",
     ]) + "<p>Already partway through? Pick the day of your first dose this cycle, and Nexdose tells you where you are, for example &ldquo;Today is week 4 of 8 in this cycle&rdquo;.</p>"),
      ("Different cycles, side by side", "<p>Each peptide keeps its own cycle, so one can be on while another is off, all on the same calendar.</p>"),
      ("Weekdays on, weekends off", "<p>Some schedules pulse: doses on weekdays and a break at weekends. Choose <strong>Every weekday</strong> and Nexdose handles the weekend gaps, inside your longer on and off cycle too.</p>"),
      (f"Part of Nexdose Plus {PLUS}", '<p>Cycle scheduling is a Plus feature, a one-time purchase that also includes dose increases, supply tracking, Levels and PDF reports. <a href="../plus/">See Plus</a></p>'),
      ],
     "web-cycles",
     note="Nexdose follows the cycle you enter. It doesn't recommend cycle lengths or give medical advice.")


# Brand-name search pages. Rules: tracking help only, no health or results claims, ® on first use,
# and a clear "not affiliated" note on every page. Screenshots use generic sample data.
PRIVATE = ("Private by design", "<p>No account, no ads, and no tracking. Your data stays on your iPhone, with optional backup to your own iCloud. Nothing is shared with a drug maker, pharmacy or provider unless you export it yourself.</p>")
LOG_ANYWHERE = ("<strong>Log it your way:</strong> one tap in the app, a Lock Screen widget, your Apple Watch, or Siri.")
FREE_FAQ = ("Is it free?", "Yes. The core tracker is free, with no ads and no account. Plus is a one-time purchase, not a subscription.")
ADVICE = "Nexdose is a tracking tool. It doesn't give medical advice, recommend doses, or replace your prescriber's instructions."

page("ozempic-wegovy-shot-tracker/",
     "Ozempic® and Wegovy® Shot Tracker for iPhone | Nexdose",
     "Track your weekly Ozempic® or Wegovy® shot with Nexdose: a shot-day calendar, reminders, site rotation and one-tap logging. Free, private, no account. Not affiliated with Novo Nordisk.",
     "A shot tracker for Ozempic® and Wegovy®",
     "On a weekly semaglutide pen like Ozempic® or Wegovy®? Nexdose puts shot day on your calendar, reminds you when it's time, and logs it in one tap. Schedule it once and forget it.",
     "upcoming", "Nexdose Upcoming Shots list showing the next dose and site for each item, with sample names",
     [("Set up your pen in a minute", ol([
         "Add your medicine by name, for example <strong>Ozempic</strong> or <strong>Wegovy</strong>, and the dose your prescriber gave you.",
         "Choose <strong>Weekly</strong>, then pick your shot day and time.",
         "Start from your last shot, and Nexdose fills in every week ahead on the calendar.",
     ])),
      ("Shot day, handled", ul([
          "<strong>A reminder</strong> at the time you choose, every week.",
          "<strong>Traveling or running late?</strong> Move or skip one dose, and the rest of your schedule stays put.",
          LOG_ANYWHERE,
          f'<strong>Site rotation.</strong> Each shot comes with a suggested site, and a body map shows where you went last. <a href="../injection-site-rotation/">How site rotation works</a>',
      ])),
      ("When your dose changes", ul([
          f"<strong>Step-ups, planned once.</strong> If your prescriber has you stepping up over time, enter the plan and Nexdose moves to the next dose on the date you set. {PLUS}",
          f"<strong>Pen supply.</strong> Enter what's in each pen, and Nexdose counts down as you log and puts a reorder reminder on your calendar. {PLUS}",
      ])),
      ("Your own record", ul([
          "Log your weight and body stats and see charts against your own goal.",
          "Add notes to any dose, so you remember how the week went.",
          f"Export your history as a CSV or a clean PDF to bring to your next appointment. {PLUS}",
      ])),
      PRIVATE,
      ],
     "web-ozempic",
     note=ADVICE,
     faq=[("Does Nexdose work with Ozempic® and Wegovy®?", "Yes. Add either one by name with a weekly schedule. Nexdose works with any injection your provider prescribes, so it doesn't depend on a brand list."),
          ("Is Nexdose made by Novo Nordisk?", "No. Nexdose is an independent app. It is not affiliated with or endorsed by Novo Nordisk."),
          ("I take more than one medicine. Can I track them all?", "Yes. Each one gets its own schedule, color and site history on the same calendar."),
          FREE_FAQ],
     tm="Ozempic® and Wegovy® are registered trademarks of Novo Nordisk A/S. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by Novo Nordisk. Brand names are used only to describe what you can track.")

page("mounjaro-zepbound-shot-tracker/",
     "Mounjaro® and Zepbound® Shot Tracker for iPhone | Nexdose",
     "Track your weekly Mounjaro® or Zepbound® shot, from a pen or a vial. Nexdose schedules shot day, reminds you, rotates sites and logs in one tap. Free, private. Not affiliated with Eli Lilly.",
     "A shot tracker for Mounjaro® and Zepbound®",
     "Whether your tirzepatide comes in a pen or a vial, the hard part is remembering which day it is. Nexdose keeps your weekly Mounjaro® or Zepbound® shot on a calendar, reminds you on shot day, and logs it in one tap.",
     "today", "Nexdose Today's Shots list with the next injection site for each item, with sample names",
     [("Schedule it once, then forget it", ul([
         "<strong>Weekly on your day.</strong> Add your medicine by name, choose Weekly, and pick a day and time.",
         "<strong>Every week, already there.</strong> Your shots appear on the calendar months ahead.",
         "<strong>Plans change.</strong> Move or skip one dose and only that dose changes.",
         LOG_ANYWHERE,
     ])),
      ("Pens and vials", ul([
          "Log the dose your prescriber gave you.",
          f"<strong>Supply tracking:</strong> enter what's in each pen or vial, see what's left on a progress bar, and get reorder reminders on your calendar. {PLUS}",
      ])),
      ("Stepping up over time?", f"<p>Enter your prescriber's step-up plan once, and Nexdose moves to the next dose on the date you set. A preview chart shows the whole plan. {PLUS}</p>"),
      ("Rotate sites without thinking", f'<p>A body map shows where each shot went, and the next one comes with a suggested site. Don\'t need it? Turn it off. <a href="../injection-site-rotation/">How site rotation works</a></p>'),
      ("Stay motivated", "<p>Earn badges for streaks, doses logged and on-time shots, and log your weight against your own goal. It's a logbook that cheers you on.</p>"),
      PRIVATE,
      ],
     "web-mounjaro",
     note=ADVICE,
     faq=[("Does Nexdose work with Mounjaro® and Zepbound®?", "Yes. Add either one by name with a weekly schedule. Nexdose works with any injection your provider prescribes, from a pen or a vial."),
          ("Is Nexdose made by Eli Lilly?", "No. Nexdose is an independent app. It is not affiliated with or endorsed by Eli Lilly and Company."),
          ("Can I see my past shots?", "Yes. Shot History groups every dose logged by medicine, or by date, and you can export it."),
          FREE_FAQ],
     tm="Mounjaro® and Zepbound® are registered trademarks of Eli Lilly and Company. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by Eli Lilly and Company. Brand names are used only to describe what you can track.")

page("telehealth-glp-1-tracker/",
     "GLP-1 Shot Tracker for Online and Telehealth Programs | Nexdose",
     "Get your GLP-1 through an online program like Ro or Hims &amp; Hers? Nexdose keeps your shots on a calendar, reminds you, tracks supply and keeps a log for check-ins. Free, private. Not affiliated.",
     "Prescribed online? Keep your shots on track.",
     "When your GLP-1 comes through an online program such as Ro or Hims &amp; Hers, your medicine arrives in the mail and staying on schedule happens at home. Nexdose keeps every shot on a calendar, reminds you on shot day, and keeps a clean log for your next check-in.",
     "weight", "Nexdose weight log with goal progress and chart",
     [("Pen or vial, it works the same", ol([
         "Add your medicine by the name on your label, with the dose your prescriber gave you.",
         "Choose your schedule: weekly, daily, or custom, with a reminder at the time you pick.",
         "Log each shot in one tap, from the app, a widget, your Apple Watch, or Siri.",
     ])),
      ("Know when to reorder", f"<p>Shipments take time. Enter what's in each pen or vial, and Nexdose counts down as you log, shows what's left, and puts a reorder reminder on your calendar before you run out. {PLUS}</p>"),
      ("Ready for your next check-in", ul([
          "Your shot history, grouped by medicine or by date.",
          "Weight and body stats charted against your own goal.",
          "Notes and symptoms you logged along the way.",
          f"A CSV or clean PDF report you can share with your provider. {PLUS}",
      ])),
      ("Dose changes between visits", f"<p>If your prescriber plans step-ups, enter the plan once and Nexdose moves you to the next dose on the date you set. {PLUS}</p>"),
      ("Yours, not your program's", "<p>Nexdose doesn't connect to any telehealth service, pharmacy or drug maker. No account, no ads, and your data stays on your iPhone, with optional backup to your own iCloud. You decide what to share.</p>"),
      ],
     "web-telehealth",
     note=ADVICE,
     faq=[("Does Nexdose connect to my telehealth account?", "No. Nexdose doesn't link to any telehealth service or pharmacy. You enter your schedule yourself, and your data stays on your iPhone."),
          ("Is Nexdose part of Ro or Hims &amp; Hers?", "No. Nexdose is an independent app, and it isn't affiliated with or endorsed by any telehealth company."),
          ("My medicine comes in a vial. Does that work?", "Yes. Add it by name, log each dose, and with Plus, track what's left in each vial."),
          FREE_FAQ],
     tm="Ro and Hims &amp; Hers are trademarks of their respective owners. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by Ro, Hims &amp; Hers, or any telehealth provider, pharmacy or drug maker. Names are used only to describe where some people get their prescriptions.")


# Educational page: keeping muscle while losing weight on a GLP-1. Rules: general guidance only, every figure
# attributed to its source, no dose or gram instructions, no results claims, Russ's story framed as his own.
SRC = [
    ("Mozaffarian D, et al. Nutritional priorities to support GLP-1 therapy for obesity: a joint advisory from the American College of Lifestyle Medicine, the American Society for Nutrition, the Obesity Medicine Association, and The Obesity Society. 2025.",
     "https://pmc.ncbi.nlm.nih.gov/articles/PMC12125019/"),
    ("Neeland IJ, Linge J, Birkenfeld AL. Changes in lean body mass with glucagon-like peptide-1-based therapies and mitigation strategies. Diabetes, Obesity and Metabolism. 2024.",
     "https://pubmed.ncbi.nlm.nih.gov/38937282/"),
    ("Centers for Disease Control and Prevention. Adult activity: an overview (Physical Activity Guidelines for Americans).",
     "https://www.cdc.gov/physical-activity-basics/guidelines/adults.html"),
]


def cite(n):
    return f'<sup><a href="#src-{n}" aria-label="Source {n}">{n}</a></sup>'


SOURCES_HTML = '<ol class="sources">' + "".join(
    f'<li id="src-{i}">{t} <a href="{u}" rel="noopener">{u.split("//")[1].split("/")[0]}</a></li>'
    for i, (t, u) in enumerate(SRC, 1)) + "</ol>"

# Lucide-style line icons (24x24) used on this page.
IC = {
    "protein": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    "strength": '<path d="M6.5 6.5v11M17.5 6.5v11M3 9.5v5M21 9.5v5M6.5 12h11"/>',
    "water": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "meat": '<path d="M15.4 15.63a7.875 6 135 1 1 6.23-6.23 4.5 3.43 135 0 0-6.23 6.23"/><path d="m8.29 12.71-2.6 2.6a2.5 2.5 0 1 0-1.65 4.65A2.5 2.5 0 1 0 8.7 18.3l2.59-2.59"/>',
    "egg": '<path d="M12 22c6.23-.05 7.87-5.57 7.5-10-.36-4.34-3.95-9.96-7.5-10-3.55.04-7.14 5.66-7.5 10-.37 4.43 1.27 9.95 7.5 10z"/>',
    "bean": '<path d="M10.165 6.598C9.954 7.478 9.64 8.36 9 9c-.64.64-1.521.954-2.402 1.165A6 6 0 0 0 8 22c7.732 0 14-6.268 14-14a6 6 0 0 0-11.835-1.402Z"/><path d="M5.341 10.62a4 4 0 1 0 5.279-5.28"/>',
    "seed": '<path d="M2 22 16 8M3.47 12.53 5 11l1.53 1.53a3.5 3.5 0 0 1 0 4.94L5 19l-1.53-1.53a3.5 3.5 0 0 1 0-4.94ZM7.47 8.53 9 7l1.53 1.53a3.5 3.5 0 0 1 0 4.94L9 15l-1.53-1.53a3.5 3.5 0 0 1 0-4.94ZM11.47 4.53 13 3l1.53 1.53a3.5 3.5 0 0 1 0 4.94L13 11l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/>',
    "swap": '<path d="m17 2 4 4-4 4M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4M21 13v1a4 4 0 0 1-4 4H3"/>',
    "shake": '<path d="m6 8 1.75 12.28a2 2 0 0 0 2 1.72h4.54a2 2 0 0 0 2-1.72L18 8M5 8h14M7 15a6.47 6.47 0 0 1 5 0 6.47 6.47 0 0 0 5 0M12 8l1-6h2"/>',
}
PROTEIN, STRENGTH, WATER = "#e0457b", "#6a3fd6", "#2f7fe0"


def icon(name, small=False):
    cls = "f-icon sm" if small else "f-icon"
    return (f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg></span>')


def icon_list(items):
    """List with a colored icon and a colored title line per item: (icon, color, title, text)."""
    return '<ul class="icon-list">' + "".join(
        f'<li style="--c:{c}">{icon(i, True)}<div><span class="il-title">{t}</span>{x}</div></li>' for i, c, t, x in items) + "</ul>"


def habit(n, ic, color, title, body):
    return (f'<div class="habit" style="--c:{color}"><div class="h-head">{icon(ic)}<div><p class="h-num">Habit {n}</p>'
            f'<h2>{title}</h2></div></div>{body}</div>')


STORY = icon_list([
    ("protein", PROTEIN, "Protein first, every meal", "I'm not doing keto or any special diet. I just make sure I get my protein, and I don't track carbs or fat. They end up on my plate anyway."),
    ("heart", "#2fa45a", "Lean protein sits better with me", "When I eat a lot of carbs, sugar, bread, pasta or pizza, I get bloated and crampy, and end up with diarrhea or constipation. Meals built around good protein don't do that to me."),
    ("target", "#f08c1c", "It's harder than it sounds", "How much protein? Some days it feels like more than I can eat. I get full fast on a GLP-1, and that's exactly why the protein goes first."),
    ("water", WATER, "Water and weights round it out", "I drink lots of water, and I keep up my resistance training."),
])

# Russ's own picks, in his words (2026-12-07). Brands are his personal choices: no links, nothing sponsored.
FOODS = ('<h3 class="il-head">My go-to protein foods</h3><p>I try to get most of my protein from food, not supplements, whenever I can.</p>' + icon_list([
    ("meat", "#e0457b", "Meat and fish", "Fish, poultry, lean beef and pork, and jerky of all kinds, as long as it has no added sugar."),
    ("egg", "#e0a312", "Eggs and dairy", "Eggs, cottage cheese, hard cheeses and Greek yogurt. My wife loves Chobani protein drinks."),
    ("bean", "#b8662c", "Beans", "Black beans, pinto beans, honestly any beans. Soy works too, though I'm not a tofu fan."),
    ("seed", "#14a3a8", "Nuts and seeds", "Any nuts, in moderation (roasted peanuts in the shell are my favorite), plus quinoa, pepitas, edamame, chickpeas and chia seeds."),
    ("swap", "#5b5fd6", "Everyday swaps", "Protein pasta and keto tortillas. A protein bar now and then, but read the label: most have sugar or sugar alcohols."),
    ("shake", "#d14bc4", "Shakes", "For me, a shake on top of normal food is what makes my protein goal doable. Homemade tastes a lot better than store-bought. I use Optimum Nutrition Gold Standard 100% Whey in Vanilla Ice Cream, because with vanilla I can make any other flavor (you can't do that with chocolate). I also add unflavored Vital Proteins Collagen Peptides. My 8 favorite recipes are on the <a href=\"../protein-smoothie-recipes/\">Russipes page</a>, with free printable cards."),
]) + '<p class="note">Brands are just what I use. Nobody pays me to mention them.</p>')


def rcard(color, img, alt, title, text, caption=""):
    cap = f'<span class="r-cap">{caption}</span>' if caption else ""
    return (f'<div class="r-card" style="--c:{color}"><div class="r-img"><picture><source srcset="../assets/shots/{img}.webp" type="image/webp">'
            f'<img src="../assets/shots/{img}.jpg" alt="{alt}" width="600" height="704" loading="lazy"></picture>{cap}</div>'
            f'<h3>{title}</h3><p>{text}</p></div>')


# Third card: Daily check-ins once 1.6 is live, otherwise the shot calendar.
THIRD = (rcard(WATER, "mm-checkins", "Nexdose Daily check-in intro with Water, Protein and Move",
               "Daily check-ins", "Tap Water, Protein and Move once a day and watch your week fill in, with badges along the way. No counting grams or calories.")
         if CHECKINS_LIVE else
         rcard(WATER, "mm-calendar", "Nexdose month calendar with each shot marked by a colored symbol",
               "Your shots, handled", "A calendar, shot-day reminders and one-tap logging, so the routine around your shot is the only thing to think about."))
ROUTINE = ('<div class="routine">'
           + rcard(PROTEIN, "mm-lean-mass", "Nexdose body composition with body fat, lean mass and a lean mass chart, using sample data",
                   "Weigh-ins and lean mass", "Log your weight, and optionally body fat, and see lean mass charted next to it. Weight alone doesn't tell the whole story.")
           + rcard(STRENGTH, "mm-photos", "Nexdose progress photo grid with dates, using a sample image",
                   "Progress photos", "Add a photo now and then. They stay private on your iPhone, behind your app lock.", "Sample image")
           + THIRD + "</div>")

page("keep-muscle-on-glp-1/",
     "How to Keep Muscle on a GLP-1: Protein, Strength Training and Water | Nexdose",
     "Losing weight on a GLP-1? Some of what you lose can be muscle. What common guidance says about protein, strength training and water, plus one GLP-1 user's own routine.",
     "How to keep muscle on a GLP-1",
     "When a GLP-1 turns down your appetite, the weight can come off quickly, and not all of it is fat. Here's why muscle is worth protecting, the three everyday habits that guidance points to again and again, and how I fit them into my own week.",
     # Right column: the Today screen with the Water, Protein and Move check-ins once 1.6 is live.
     *(("today-checkins", "Nexdose Today screen with today's shots and the Daily check-in chips for Water, Protein and Move")
       if CHECKINS_LIVE else ("weight", "Nexdose weight log with goal progress and chart")),
     [("Why muscle matters when you're losing weight",
       f"<p>When you lose weight, some of what you lose is lean mass, and part of lean mass is muscle. In one large trial of weekly semaglutide, about 38% of the weight people lost was lean mass, according to a 2025 joint advisory from four obesity and nutrition societies.{cite(1)} Across studies, the share has ranged widely, from about 15% to as much as 60%, depending on who was studied and the medicine used.{cite(2)}</p>"
       f"<p>Lean mass also includes water, organs and bone, so not all of it is muscle. Still, the same advisory lists preserving muscle and bone mass among its nutrition priorities for people on GLP-1 medicines.{cite(1)} That's why the conversation is shifting from &ldquo;how much did I lose&rdquo; to &ldquo;what did I lose&rdquo;.</p>"),
      ("", habit(1, "protein", PROTEIN, "Protein first",
       f"<p>GLP-1 medicines can leave you full on much less food. The joint advisory notes that low protein intake from reduced appetite may contribute to muscle loss.{cite(1)} When every meal is smaller, eating the protein first means it doesn't get crowded out.</p>"
       f"<p><strong>How much?</strong> That depends on you. For context, the advisory notes that the general adult reference is 0.8 grams of protein per kilogram of body weight a day, and that higher targets, such as 1.2 to 1.6 g/kg a day, have been proposed during active weight loss.{cite(1)} Your care team or a registered dietitian can help you work out the right amount for your body and your health.</p>")),
      ("", habit(2, "strength", STRENGTH, "Strength training",
       f"<p>The advisory recommends resistance training to help preserve muscle and bone during GLP-1 treatment.{cite(1)} For adults in general, the CDC says to aim for at least 2 days a week of muscle-strengthening activity that works all major muscle groups, along with 150 minutes a week of moderate activity such as brisk walking.{cite(3)}</p>"
       "<p>Strength work can be free weights, machines, bands, or bodyweight moves like squats, push-ups and lunges. New to it? A trainer, a physical therapist or your care team can help you start safely.</p>")),
      ("", habit(3, "water", WATER, "Water",
       f"<p>Nausea, vomiting and diarrhea can happen on GLP-1 medicines, especially early on, and they can lead to dehydration. The advisory says efforts should be made to prevent dehydration, and it encourages adequate fluids, which also help with constipation.{cite(1)} Ask your care team how much fluid is right for you.</p>")),
      ("What works for me",
       '<div class="maker"><p>I\'ve been on tirzepatide for almost a year, alongside regular exercise and resistance training. Honestly, losing muscle scares me. I want to stay strong while the weight comes off. Here\'s what works for me. It\'s my own experience, not advice.</p>'
       + STORY + FOODS +
       '<p class="note">Russ, maker of Nexdose &middot; <a href="../about/">About</a></p></div>'),
      ("Keep track of your routine",
       "<p>I built Nexdose to keep my own weekly shot on schedule, and it helps with the rest of the routine too.</p>"
       + ROUTINE +
       "<p>It's a logbook, not a coach. Nexdose doesn't tell you what to eat or how to train.</p>"),
      ("Sources", SOURCES_HTML),
      ],
     "web-muscle",
     top_cta=False,
     img_size=(660, 635) if CHECKINS_LIVE else (660, 1434),
     note="This page shares general information and one person's experience. It isn't medical advice. Talk with your care team before you change how you eat, drink or exercise.",
     faq=[("Do GLP-1 medicines cause muscle loss?", "Losing weight usually includes losing some lean mass, and that's true on GLP-1 medicines too. How much varies between studies and between people. Your care team can talk with you about your own situation."),
          ("How much protein do I need on a GLP-1?", "It depends on you. A 2025 joint advisory from four obesity and nutrition societies notes 0.8 g per kg of body weight a day as the general adult reference, and says higher targets, such as 1.2 to 1.6 g/kg a day, have been proposed during active weight loss. Your care team or a registered dietitian can help you set your own."),
          ("Do I have to do keto or count macros?", "No diet is required to put protein first. Some people, like the maker of Nexdose, simply make sure each meal starts with protein and don't track anything else. Ask your care team what fits you."),
          ("Does Nexdose count calories or macros?", "No. Nexdose tracks your shots, weigh-ins, body stats and progress photos." + (" Daily check-ins let you tap Water, Protein and Move once a day, without counting grams or calories." if CHECKINS_LIVE else "")),
          FREE_FAQ])
