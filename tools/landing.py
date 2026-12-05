"""Search landing pages: one page per thing people search for. Text comes from Russ's approved drafts doc."""
from page import render, write, store_link

PAGES = [
    ("glp-1-shot-tracker/", "GLP-1 shot tracker"),
    ("injection-site-rotation/", "Injection site rotation"),
    ("shot-schedule/", "Shot schedule calendar"),
    ("cycle-scheduler/", "On and off cycles"),
    ("printable-shot-log/", "Free printable shot log"),
    ("ozempic-wegovy-shot-tracker/", "Ozempic® and Wegovy® tracker"),
    ("mounjaro-zepbound-shot-tracker/", "Mounjaro® and Zepbound® tracker"),
    ("telehealth-glp-1-tracker/", "GLP-1 from an online program"),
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


def shot(f, alt):
    return (f'<figure class="shot plus-shot"><picture><source srcset="../assets/shots/{f}.webp" type="image/webp">'
            f'<img src="../assets/shots/{f}.jpg" alt="{alt}" width="660" height="1434"></picture></figure>')


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def page(slug, title, desc, h1, intro, img, alt, sections, campaign, note="", faq=None, tm=""):
    btn = f'<a class="btn" href="{store_link(campaign)}">Get Nexdose free</a>'
    secs = "".join(f"<h2>{h}</h2>{b}" for h, b in sections)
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
{btn}
<p class="note">Free for iPhone, with an Apple Watch app. No account, no ads, no subscription.</p>
</div>
<div class="l-shot">{shot(img, alt)}</div>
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
