from page import render, write, store_link
# What's new: every update, newest first, by date and theme. No version numbers in public copy.
# Each entry: (iso date, shown date, title, intro, [(item, plus?)], image or None, link or None)
# image = (file in assets/shots, alt, width, height, caption)
P, F = True, False
# RELEASE_DATE for the light mode + care-team report update: set to the day it goes live on the App Store.
RELEASE_ISO, RELEASE_SHOWN = "2026-12-14", "December 14, 2026"
# PILLS_ISO / PILLS_SHOWN: set to the day the pills update goes live on the App Store.
PILLS_ISO, PILLS_SHOWN = "2026-12-24", "December 24, 2026"
# PLANS_ISO / PLANS_SHOWN: set to the day the Plus plans + habit reminders update goes live on the App Store.
PLANS_ISO, PLANS_SHOWN = "2026-12-22", "December 22, 2026"
UPDATES = [
 (PILLS_ISO, PILLS_SHOWN, "Now for pills, too",
  "Track shots, pills or both in the same place, including a daily GLP-1 pill like the Wegovy\u00ae pill (oral semaglutide).",
  [("Choose \u201cShot\u201d or \u201cPill\u201d when you add a medication", F),
   ("See both on Today, your calendar, widgets and Apple Watch", F),
   ("Say \u201cLog a pill in Nexdose\u201d and Siri asks which one", F),
   ("Habit reminders now name just the habits you've turned on", F)],
  ("today-pill", "Nexdose Today screen titled Shots and Pills, with a GLP-1 pill and a GLP-1 shot both due at 8:00 AM, and the Water, Protein and Move check-ins", 660, 690, ""),
  ("how-to/#pill", "How to add a pill")),
 (PLANS_ISO, PLANS_SHOWN, "New Plus plans and habit reminders",
  "Pick the Plus plan that suits you, and get a nudge for your daily habits if you want one.",
  [("Nexdose Plus now comes as Annual, Monthly or Lifetime. Annual starts with a 7-day free trial, then $34.99 a year until cancelled", F),
   ("Notes and symptoms are now free for everyone", F),
   ("Turn on a reminder for Water, Protein and Move. You choose how often and between which hours", F),
   ("Already have Plus? You keep it", F)],
  ("paywall", "Nexdose Plus screen: Try Plus free for 7 days, with the Annual, Monthly and Lifetime plans", 660, 1280, ""),
  ("plus/", "Compare Free and Plus")),
 (RELEASE_ISO, RELEASE_SHOWN, "A fresh new look and a better report for your care team",
  "Nexdose: GLP-1 Tracker gets a clean white Light mode, a clearer report to bring to your appointments, and more ways to see your progress beyond the scale.",
  [("A clean new white Light mode", F),
   ("Care-team report redesigned: a 2-page summary with your dose changes, weight trend, side effects, check-ins and your own questions", P),
   ("Touch and drag the weight chart to see any day", F),
   ("Fat and lean mass changes on your Today journey card", F),
   ("Streaks on your daily Water, Protein and Move check-ins", F),
   ("Move a single shot or a whole cycle", F),
   ("Faster launch and calendar, with fixes and polish", F)],
  ("report", "Nexdose care-team report, page one: questions for your care team, medications, shots, side effects and daily check-ins, using a sample name", 660, 1434, "Sample report"),
  ("plus/", "What comes with Nexdose Plus")),
 ("2026-12-08", "December 8, 2026", "Daily check-ins: Water, Protein, Move",
  "Small daily habits, one tap each. Tap Water, Protein and Move once a day on Today and watch your week fill in with dots.",
  [("Water, Protein and Move chips on Today, with a dot for each day of the week", F),
   ("New check-in badges in your Trophy case as your week fills in", F),
   ("A short intro when your goal is weight loss or you track your weight", F),
   ("Waist measurements alongside your weigh-ins", F),
   ("Journey and weigh-in cards on Today that you can dismiss when you don't need them", F)],
  ("today-checkins", "Nexdose Today screen with the Daily check-in chips for Water, Protein and Move, each with a week of dots", 660, 635, ""),
  ("keep-muscle-on-glp-1/", "Why these three? How to keep muscle on a GLP-1")),
 ("2026-12-04", "December 4, 2026", "Today, weigh-ins and progress photos",
  "Nexdose now opens on Today, and you can see your progress, not just your numbers.",
  [("Today: your next shot and where to inject, your journey with your latest photo, new badges and a helpful tip", F),
   ("Progress photos: watch them as a slideshow, compare two side by side, and share a before-and-after only if you choose", F),
   ("Photos stay behind your app lock, never show in notifications or widgets, and never leave your phone unless you share them", F),
   ("Weigh-ins with body fat and muscle, a goal and a chart", F),
   ("Weight from Apple Health", P),
   ("Choose what goes in your PDF report: weight, levels, supply, photos and badges", P),
   ("Larger text fits throughout, long names show in full, and light mode is easier to read", F),
   ("A shorter welcome tour, a \"Repeats on\" summary when you set a schedule, and future doses greyed out so you don't log one early", F)],
  ("mm-photos", "Nexdose progress photo grid with dates, using sample images", 600, 704, "Sample images"),
  None),
 ("2026-11-28", "November 28, 2026", "Badges, step-by-step setup and Supply",
  "A logbook that cheers you on, and a simpler way to add each peptide.",
  [("Badges for streaks, doses logged, on-time shots, site rotation and more, with a Trophy case at the top of Today", F),
   ("Add a photo or avatar and a nickname. It stays on your phone, no account", F),
   ("Step-by-step setup: goal, schedule, cycle, sites, then optional extras", F),
   ("Shot History grouped by peptide, with a By date switch and your totals at the top", F),
   ("Turn site tracking off for just one peptide, and see each site area's zones on the body map", F),
   ("Supply cards with a progress bar, 60 and 80 click pens, and reorder reminders on your calendar", P),
   ("Dose-up preview chart with quick + and − buttons for each step", P),
   ("An example Levels graph that shows how it works", P)],
  ("trophies", "Nexdose Trophy case with streak and doses-logged badges", 660, 1434, ""),
  None),
 ("2026-11-25", "November 25, 2026", "Nexdose Plus",
  "Extras for people who want more. The core app stays free with no ads.",
  [("On and off cycles", P), ("Dose-up plans", P), ("Levels: a half-life graph of estimated levels", P),
   ("PDF reports for your provider", P), ("The detailed 72-site body map", P),
   ("If you installed Nexdose before November 25, 2026, Plus is yours free", F)],
  ("plus", "Nexdose Plus screen listing the upgrade features", 660, 1434, ""),
  ("plus/", "Compare Free and Plus")),
 ("2026-11-12", "November 12, 2026", "Nexdose launches",
  "A simple, private calendar for your shots. Schedule it once and Nexdose remembers.",
  [("Daily, weekly, monthly, every weekday or custom schedules", F),
   ("Log a shot in one tap, or from a widget, your Apple Watch or Siri", F),
   ("A body map that suggests where to inject next", F),
   ("Reminders, plus move or skip a single dose without changing your schedule", F),
   ("An optional Face ID or passcode lock", F),
   ("No account, no ads, and your data stays on your iPhone", F)],
  ("calendar", "Nexdose calendar showing logged and upcoming shots for the month", 660, 1434, ""),
  ("how-to/", "How to use Nexdose")),
]

def tag(plus):
    return ' <span class="tag">Plus</span>' if plus else ""

def entry(d):
    iso, shown, title, intro, items, img, link = d
    lis = "".join(f"<li>{t}{tag(p)}</li>" for t, p in items)
    more = f'<p><a href="../{link[0]}">{link[1]}</a></p>' if link else ""
    pic = ""
    if img:
        f, alt, w, h, cap = img
        capspan = f'<span class="r-cap">{cap}</span>' if cap else ""
        pic = (f'<figure class="u-shot"><div class="r-img" style="--c:#6a3fd6"><picture><source srcset="../assets/shots/{f}.webp" type="image/webp">'
               f'<img src="../assets/shots/{f}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>{capspan}</div></figure>')
    return (f'<article class="update" id="{iso}"><div class="u-text"><p class="u-date"><time datetime="{iso}">{shown}</time></p>'
            f'<h2>{title}</h2><p>{intro}</p><ul class="u-list">{lis}</ul>{more}</div>{pic}</article>')

body = f'''
<section><div class="wrap">
<h1>What's new in Nexdose</h1>
<p class="lead">Nexdose keeps getting better, and every update is free to download. Here's what's changed, newest first. Features marked <span class="tag" style="margin-left:0">Plus</span> come with <a href="../plus/">Nexdose Plus</a>. Everything else is free.</p>
<a class="btn" href="{store_link('web-updates')}">Download on the App Store</a>
<div class="updates">{"".join(entry(u) for u in UPDATES)}</div>
<p class="note">Wegovy&reg; is a registered trademark of Novo Nordisk A/S. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by Novo Nordisk.</p>
<p class="note">Have an idea for the next update? Send it from inside the app, or email <a href="mailto:contact@nexdose.app">contact@nexdose.app</a>.</p>
</div></section>
'''
write("whats-new/", render("whats-new/", "What's New in Nexdose: App Updates",
 "Every Nexdose update, newest first: pill tracking, new Plus plans and habit reminders, a new Light mode and care-team report, Daily check-ins, Today, progress photos, badges, step-by-step setup, Supply and Nexdose Plus.", body))
