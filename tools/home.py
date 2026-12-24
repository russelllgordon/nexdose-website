# Home signup band: the New Year, New Routine challenge until it ends Jan 27, 2027, then general updates.
import datetime
HOME_SIGNUP = (("Join the New Year, New Routine challenge", "One small routine step by email each Monday from Dec 28 to Jan 27, with a Russipe to go with it. Free, and you can leave anytime.", "Join the challenge")
               if datetime.date.today() <= datetime.date(2027, 1, 27) else
               ("Get Nexdose updates", "New Russipes, free printables and app news, about twice a month.", "Sign up"))
from page import render, write, APPSTORE, store_link, CHECKINS_LIVE, signup_band
ld = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"MobileApplication","name":"Nexdose: GLP-1 Tracker","alternateName":"Nexdose","operatingSystem":"iOS 18 or later","applicationCategory":"HealthApplication","description":"A simple, private GLP-1 tracker: a shot and pill dose calendar for your weekly GLP-1 shot, daily pills and other injections. One-tap logging, site rotation, reminders, daily check-ins, weight with fat and lean mass, and a report for your care team. No account, no ads.","offers":[{"@type":"Offer","price":"0","priceCurrency":"USD","name":"Nexdose"}],"author":{"@type":"Person","name":"Russell Gordon"},"url":"https://www.nexdose.app/","sameAs":["https://apps.apple.com/app/id6824021246","https://www.instagram.com/nexdoseapp/","https://www.facebook.com/profile.php?id=61596660748596","https://www.threads.com/@nexdoseapp"]}
</script>
'''
# New screens for the Today + progress photos update use placeholders (file None) until final captures arrive.
shots = [("today-light","Nexdose Today screen: today's shots with the next site, Daily check-ins for Water, Protein and Move, and your journey card with fat and lean mass and a sample photo","Start on Today"),("calendar","Nexdose calendar for December with each peptide marked by its own colored symbol, and the next shots below","See your month at a glance"),("calendar-logged","Calendar with a Logged message and Undo button after tapping a shot","Log a shot in one tap"),("all-peptides","All Peptides list showing each schedule, cycle, sites and dose-up step","Every schedule in one place"),("trophies","Trophy case with streak and doses-logged badges","Earn badges as you go"),("history","Shot History grouped by peptide with totals at the top","Every dose, organized"),("body-map","Body map showing recent injection sites by zone","Rotate sites without thinking"),("levels","Levels graph showing estimated levels between shots","See your levels"),("weight","Log Weight screen with start, now and goal, progress photos, and body composition with body fat, lean mass and waist, using sample numbers","Fat, lean mass and waist"),("report","Care-team report, page one: questions for your care team, medications, shots, side effects and daily check-ins, using a sample name","A report for your care team"),("tour-photos","See your progress screen from the Nexdose tour: progress photos become a slideshow and a before-and-after, kept behind your app lock","Progress photos, kept private")]
def fig(f,a,c,kind="",w=660,ht=1434):
    return f'<figure class="shot {kind}"><picture><source srcset="assets/shots/{f}.webp" type="image/webp"><img src="assets/shots/{f}.jpg" alt="{a}" width="{w}" height="{ht}" loading="lazy"></picture><figcaption>{c}</figcaption></figure>'
def shot(f,a,c):
    return fig(f,a,c) if f else ph(a,c)
def ph(label,c,kind=""):
    return f'<figure class="shot {kind}"><div class="ph">{label}<br><small>Screenshot coming</small></div><figcaption>{c}</figcaption></figure>'
rows = [
 ("iPhone","The whole app, built to be quick.", "".join(shot(*s) for s in shots)),
 ("Widgets","Log from your Home Screen or Lock Screen without opening the app.", fig("widget-home","Home Screen widget listing next shots with check buttons","Your next shots on the Home Screen",w=660,ht=1435)+fig("widget-logged","Home Screen widget showing a shot marked Logged","Tap the check to log",w=660,ht=1435)+fig("widget-lock","Lock Screen widget showing the next shot and injection site","Your next shot on the Lock Screen")),
 ("Apple Watch","See today's shots and log from your wrist.", fig("watch-today","Apple Watch showing today's shots with check buttons","Today's shots on your wrist","watch",396,484)+fig("watch-logged","Apple Watch confirming a shot was logged, with the next shot below","Tap to log","watch",396,484)+fig("watch-complication","Watch face with the Nexdose complication showing the next shot day","Your next shot on your watch face","watch",396,484)),
 ("iPhone Duo","Made for the big screen: your calendar and today's shots side by side.", fig("duo-open","iPhone Duo unfolded with the calendar and Today's Shots side by side","Calendar and today, side by side","wide",1100,774)+fig("duo-body-map","iPhone Duo unfolded showing the full-size body map","A bigger body map","wide",1100,774)+fig("duo-cover","iPhone Duo cover screen with the calendar and today's shots","Works folded too","",660,960)),
 ("Siri","Log a shot with your voice, hands-free.", '<div class="siri"><p class="bubble">&ldquo;Hey Siri, log <em>[peptide name]</em> in Nexdose.&rdquo;</p><p class="bubble-note">Use the name you gave the peptide in Nexdose, for example &ldquo;Hey Siri, log Peptide 1 in Nexdose.&rdquo;</p><p class="bubble">&ldquo;Hey Siri, log a pill in Nexdose.&rdquo;</p><p class="bubble-note">Siri asks which pill, then logs it.</p></div>'),
]
shot_html = "".join(f'<div class="shot-row"><h3>{t}</h3><p class="row-intro">{d}</p><div class="shots">{s}</div></div>' for t,d,s in rows)
features = [
 ("Start on Today","Nexdose opens on Today: your next shot and site, your daily check-ins, and your journey with fat and lean mass and your latest photo. Your calendar and Shot List are one tap away."),
 ("Log in one tap","Tap a due shot to log it. Or log from a Lock Screen widget, your Apple Watch, or Siri."),
 ("Shots or pills","Choose Shot or Pill when you add a medication. Pills skip injection sites and pen questions, and both share Today, your calendar, history, widgets and Apple Watch."),
 ("Flexible schedules","Weekly, daily, monthly, every weekday or custom. Several doses a day, on and off cycles, and mid-cycle starts."),
 ("Step-by-step setup","Adding a peptide walks you through it: goal, schedule, cycle, injection sites, then optional extras. Editing uses the same simple pages."),
 ("Badges and a Trophy case","Earn badges for streaks, doses logged, on-time shots, site rotation and more. Your Trophy case lives at the top of Today."),
 ("Smart site rotation","A body map shows where you've injected and suggests the next spot. Each site area shows its zones, and you can turn tracking off for any peptide."),
 ("Reminders","Optional notifications at each dose time. Need to change a day? Move or skip a single shot, or move a whole cycle, and your schedule carries on."),
 ("Dose increases","Plan your titration once, preview it on a chart, and Nexdose moves you up to the next dose on schedule. <span class=tag>Plus</span>"),
 ("Weight, fat and lean mass","Log weigh-ins against your own goal, and add body fat and waist if you track them. See fat and lean mass side by side, and touch and drag the chart to see any day. With Plus, weight can also come in from Apple Health."),
 ("Progress photos","Add a photo now and then to see a slideshow of them all, compare two side by side, and share a before-and-after if you choose. Photos stay behind your app lock and never appear in notifications or widgets."),
 ("Levels","See a half-life graph of your estimated levels between shots, with an example graph to show how it works. <span class=tag>Plus</span>"),
 ("Supply tracking","See what's left in each pen or vial at a glance, with support for 60 and 80 click pens and reorder reminders on your calendar. <span class=tag>Plus</span>"),
 ("A report for your care team","A clear 2-page summary to bring to your next appointment: your doses and dose changes, weight trend, side effects, check-ins and your own questions. <span class=tag>Plus</span> Or export a CSV file for free."),
 ("Light or dark, easy to read","A clean white Light mode and a rich Dark mode. Larger text fits throughout the app, and long names show in full."),
]
# Line icons (Lucide-style, drawn at 24x24) and a color for each feature card, keyed by card title.
ICON = {
 "Start on Today":('#f08c1c','<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>'),
  "Shots or pills":('#e07a1c','<path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/>'),
 "Log in one tap":('#2fa45a','<circle cx="12" cy="12" r="10"/><path d="m8.5 12 2.5 2.5 4.5-5"/>'),
 "Flexible schedules":('#6a3fd6','<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01"/>'),
 "Step-by-step setup":('#2f7fe0','<path d="m3 17 2 2 4-4M3 7l2 2 4-4M13 6h8M13 12h8M13 18h8"/>'),
 "Badges and a Trophy case":('#e0a312','<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>'),
 "Smart site rotation":('#e0457b','<circle cx="12" cy="4.5" r="1.8"/><path d="m9 21 3-7 3 7M5.5 8.5 12 10l6.5-1.5M12 10v4"/>'),
 "Reminders":('#ef6a3a','<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>'),
 "Dose increases":('#8a4fe0','<path d="M3 20h4v-4h4v-4h4V8h4V4"/><path d="M15 4h4v4"/>'),
 "Weight, fat and lean mass":('#14a3a8','<circle cx="12" cy="5" r="3"/><path d="M6.5 8a2 2 0 0 0-1.9 1.46L2.1 18.5A2 2 0 0 0 4 21h16a2 2 0 0 0 1.93-2.54L19.4 9.5A2 2 0 0 0 17.48 8Z"/>'),
 "Progress photos":('#d14bc4','<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>'),
 "Levels":('#3b6fe0','<path d="M3 3v18h18"/><path d="M7 7c1 0 1.5 9 5 9s4-4 8-4"/>'),
 "Supply tracking":('#1e9e8a','<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>'),
 "A report for your care team":('#5b5fd6','<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M16 13H8M16 17H8M10 9H8"/>'),
 "Light or dark, easy to read":('#6a3fd6','<path d="M4 7V4h16v3M9 20h6M12 4v16"/>'),
}
def feat_card(t,d):
    c,paths = ICON.get(t,('#6a3fd6','<circle cx="12" cy="12" r="9"/>'))
    icon = f'<span class="f-icon" aria-hidden="true"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{paths}</svg></span>'
    return f'<div class="card feature" style="--c:{c}">{icon}<h3>{t}</h3><p>{d}</p></div>'
feat_html = "".join(feat_card(t,d) for t,d in features)
# Daily check-ins section: shown only once the update with Water, Protein and Move is on the App Store (CHECKINS_LIVE in page.py).
checkins = '''
<section class="alt"><div class="wrap checkin-split">
<div>
<h2>Water, protein, move: a quick daily check-in</h2>
<ul class="checkins"><li style="--c:#14919b">Water</li><li style="--c:#d6364f">Protein</li><li style="--c:#3d6cf0">Move</li></ul>
<p class="section-intro">Tap each one once a day on Today and watch your week fill in with dots, then keep your streak going, with badges along the way. No counting grams or calories.</p>
<p class="section-intro"><strong>Want a nudge?</strong> Turn on an optional reminder and choose how often it comes. Once you've tapped all three, it's quiet until tomorrow.</p>
<p class="section-intro"><strong>Why these three?</strong> They're often recommended to help keep muscle while losing weight. Appetite often drops on a GLP-1, so protein comes first, with water and strength training alongside it. Ask your care team what's right for you.</p>
<a href="keep-muscle-on-glp-1/">How to keep muscle on a GLP-1</a> &middot; <a href="whats-new/">What's new</a>
</div>
<figure class="shot checkin-shot"><picture><source srcset="assets/shots/today-checkins.webp" type="image/webp"><img src="assets/shots/today-checkins.jpg" alt="Nexdose Today screen with today's shots and the Daily check-in chips for Water, Protein and Move, each with a week of dots" width="660" height="635" loading="lazy"></picture></figure>
</div></section>
''' if CHECKINS_LIVE else ""
body = f'''
<section class="hero dark"><div class="wrap">
<h1>Your GLP-1 shots and pills,<br>scheduled for you.</h1>
<p class="lead">Nexdose is a simple, private GLP-1 tracker. It puts your weekly shot, a daily pill, or both on one calendar. Schedule it once and Nexdose remembers: it reminds you, logs each dose in one tap, and shows where to inject next.</p>
<ul class="badges"><li>No account</li><li>No ads</li><li>Free core app</li><li>Your data stays on your iPhone</li></ul>
<a class="btn" href="{store_link('website')}">Download on the App Store</a>
<p class="note">Free for iPhone. Works with semaglutide (Wegovy, Ozempic and the Wegovy pill), tirzepatide (Mounjaro, Zepbound), and other injections and pills.</p>
<picture class="hero-img"><source srcset="assets/shots/hero.webp" type="image/webp"><img src="assets/shots/hero.jpg" alt="Four Nexdose screens in Light mode: the shot calendar, Today with daily check-ins and your journey, the weight log with fat and lean mass, and the care-team report" width="1376" height="628"></picture>
</div></section>
{checkins}
<section><div class="wrap checkin-split">
<div>
<h2>Shots and pills, together</h2>
<p class="section-intro">Take a weekly shot, a daily pill like the Wegovy&reg; pill (oral semaglutide), or both? Set each one up once. Nexdose puts them on the same calendar, reminds you when they're due, and logs them in one tap. Pills skip the injection questions, so setup is quick.</p>
<p class="section-intro">Prefer your voice? Say &ldquo;Log a pill in Nexdose&rdquo; and Siri asks which one. Pill tracking is free.</p>
<a href="how-to/#pill">How to add a pill</a> &middot; <a href="whats-new/">What's new</a>
</div>
<figure class="shot checkin-shot"><picture><source srcset="assets/shots/today-pill.webp" type="image/webp"><img src="assets/shots/today-pill.jpg" alt="Nexdose Today screen titled Shots and Pills, with a GLP-1 pill and a GLP-1 shot both due at 8:00 AM, and the Water, Protein and Move check-ins" width="660" height="690" loading="lazy"></picture></figure>
</div></section>
<section><div class="wrap checkin-split photos-split">
<div>
<h2>New: a fresh look and a better report for your care team</h2>
<p class="section-intro">Nexdose has a clean new white <strong>Light mode</strong>, and the <strong>care-team report</strong> is now a clear 2-page summary: your dose changes, weight trend, side effects, check-ins and the questions you want to ask, ready for your next appointment. <span class="tag">Plus</span></p>
<p class="section-intro"><strong>See more than the scale.</strong> Your journey card on Today now shows how much of your change is fat and how much is lean mass, and you can touch and drag the weight chart to see any day. Your daily check-ins keep a streak, and you can move a single shot or a whole cycle when plans change.</p>
<p class="section-intro">Add a progress photo now and then too. Nexdose plays them as a slideshow, lines them up side by side, and makes a before-and-after you can share, only if you choose to.</p>
<p class="section-intro"><strong>Your photos stay yours.</strong> They're stored on your iPhone behind your app lock, never shown in notifications or widgets, and never sent to us. Back them up to your own private iCloud if you like. No account, ever.</p>
<p class="section-intro">And it's still a logbook that cheers you on, with badges for streaks, doses logged, on-time shots and site rotation in your Trophy case.</p>
<a href="whats-new/">See everything that's new in Nexdose</a>
</div>
<figure class="shot checkin-shot"><div class="r-img" style="--c:#6a3fd6"><picture><source srcset="assets/shots/mm-report.webp" type="image/webp"><img src="assets/shots/mm-report.jpg" alt="Nexdose care-team report, page one: questions for your care team, medications, shots, side effects and daily check-ins, using a sample name" width="600" height="704" loading="lazy"></picture><span class="r-cap">Sample report</span></div></figure>
</div></section>

<section class="alt"><div class="wrap">
<h2>See it in action</h2>
{shot_html}
</div></section>

<section><div class="wrap">
<h2>Everything you need for your shots. Nothing you don't.</h2>
<p class="section-intro">Nexdose was built by someone who injects on a schedule and got tired of trackers that were too complicated and asked for too much.</p>
<div class="grid">{feat_html}</div>
</div></section>

<section class="alt"><div class="wrap">
<h2>Made for how you inject</h2>
<div class="grid">
<a class="card" href="glp-1-shot-tracker/" style="text-decoration:none;color:inherit"><h3>Weekly GLP-1 shot</h3><p>A calendar, a shot-day reminder and one-tap logging.</p></a>
<a class="card" href="injection-site-rotation/" style="text-decoration:none;color:inherit"><h3>Site rotation</h3><p>A body map that shows where to inject next.</p></a>
<a class="card" href="shot-schedule/" style="text-decoration:none;color:inherit"><h3>Shot schedule</h3><p>Every peptide on one calendar. Schedule it once and forget it.</p></a>
<a class="card" href="cycle-scheduler/" style="text-decoration:none;color:inherit"><h3>On and off cycles</h3><p>Set 8 weeks on, 4 off, and Nexdose does the counting.</p></a>
</div>
</div></section>

<section><div class="wrap">
<h2>Private by design</h2>
<p class="section-intro">No sign-up. No ads. No personal questions. No analytics or tracking in the app. Everything you enter, including progress photos, is stored on your iPhone, and optionally in your own private iCloud. We never see your data.</p>
<a href="privacy-policy/">Read the privacy policy</a>
</div></section>

<section class="alt"><div class="wrap">
<h2>Free to start. Plus when you want more.</h2>
<p class="section-intro">Scheduling, reminders, one-tap logging, site rotation, check-ins, weigh-ins, notes and symptoms are free, with no ads. Nexdose Plus adds the Levels graph, cycles and dose-up plans, supply tracking, a PDF report for your care team, weight import and a detailed body map.</p>
<p class="section-intro"><strong>Try Plus free for 7 days</strong>, then $34.99 a year, renewing until you cancel. Or choose $5.99 a month, or Lifetime for $59.99 once.</p>
<a class="btn secondary" href="plus/">Compare Free and Plus</a>
</div></section>

<section id="get"><div class="wrap" style="text-align:center">
<h2>Get Nexdose</h2>
<p class="section-intro" style="margin-left:auto;margin-right:auto">Free on iPhone, with an Apple Watch app. Requires iOS 18 or later.</p>
<a class="btn" href="{store_link('website')}">Download on the App Store</a>
<p class="note">Questions? Visit <a href="support/">Support</a> or email <a href="mailto:support@nexdose.app">support@nexdose.app</a>.</p>
<p class="note">Ozempic&reg; and Wegovy&reg; are registered trademarks of Novo Nordisk A/S. Mounjaro&reg; and Zepbound&reg; are registered trademarks of Eli Lilly and Company. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by either company. Brand names are used only to describe what you can track.</p>
</div></section>
''' + signup_band("home", HOME_SIGNUP[0], HOME_SIGNUP[1], r="", button=HOME_SIGNUP[2])
write("", render("", "Nexdose: GLP-1 Tracker for iPhone | Shot and Pill Dose Calendar",
 "Nexdose: GLP-1 Tracker. Schedule your weekly shot or daily pill once and Nexdose remembers: a calendar, reminders, one-tap logging, site rotation, fat and lean mass, and a report for your care team. No account, no ads.", body, ld))
