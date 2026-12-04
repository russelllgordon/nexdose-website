from page import render, write, APPSTORE, store_link
ld = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"MobileApplication","name":"Nexdose","operatingSystem":"iOS 18 or later","applicationCategory":"HealthApplication","description":"A simple, private injection tracker for weekly GLP-1 shots and other injections. One-tap logging, site rotation, reminders and reports. No account, no ads.","offers":[{"@type":"Offer","price":"0","priceCurrency":"USD","name":"Nexdose"},{"@type":"Offer","price":"14.99","priceCurrency":"USD","name":"Nexdose Plus (one-time purchase)"}],"author":{"@type":"Person","name":"Russell Gordon"},"url":"https://www.nexdose.app/","sameAs":["https://apps.apple.com/app/id6824021246","https://www.instagram.com/nexdoseapp/","https://www.facebook.com/profile.php?id=61596660748596"]}
</script>
'''
# New screens for the Today + progress photos update use placeholders (file None) until final captures arrive.
shots = [(None,"Today view with the next shot and site, a journey card, recent badges and a tip","Start on Today"),("calendar","Nexdose calendar showing logged and upcoming shots for the month","See your month at a glance"),("calendar-logged","Calendar with a Logged message and Undo button after tapping a shot","Log a shot in one tap"),(None,"Shot List with today's and upcoming shots together, each with its next injection site","Today and upcoming, in one list"),("all-peptides","All Peptides list showing each schedule, cycle, sites and dose-up step","Every schedule in one place"),("trophies","Trophy case with streak and doses-logged badges","Earn badges as you go"),("history","Shot History grouped by peptide with totals at the top","Every dose, organized"),("body-map","Body map showing recent injection sites by zone","Rotate sites without thinking"),("levels","Levels graph showing estimated levels between shots","See your levels"),("weight","Weight log with goal progress and chart","Log your weigh-ins"),(None,"Progress photos gallery with a slideshow button","Progress photos, kept private"),(None,"Side-by-side before-and-after made from two progress photos","A before-and-after to share, if you want")]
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
 ("Siri","Log a shot with your voice, hands-free.", '<div class="siri"><p class="bubble">&ldquo;Hey Siri, log <em>[peptide name]</em> in Nexdose.&rdquo;</p><p class="bubble-note">Use the name you gave the peptide in Nexdose, for example &ldquo;Hey Siri, log Peptide 1 in Nexdose.&rdquo;</p></div>'),
]
shot_html = "".join(f'<div class="shot-row"><h3>{t}</h3><p class="row-intro">{d}</p><div class="shots">{s}</div></div>' for t,d,s in rows)
features = [
 ("Start on Today","Nexdose opens on Today: your next shot and site, your journey with your latest photo, recent badges and a helpful tip. Your calendar and Shot List are one tap away."),
 ("Log in one tap","Tap a due shot to log it. Or log from a Lock Screen widget, your Apple Watch, or Siri."),
 ("Flexible schedules","Weekly, daily, monthly, every weekday or custom. Several doses a day, on and off cycles, and mid-cycle starts."),
 ("Step-by-step setup","Adding a peptide walks you through it: goal, schedule, cycle, injection sites, then optional extras. Editing uses the same simple pages."),
 ("Badges and a Trophy case","Earn badges for streaks, doses logged, on-time shots, site rotation and more. Your Trophy case lives at the top of Today."),
 ("Smart site rotation","A body map shows where you've injected and suggests the next spot. Each site area shows its zones, and you can turn tracking off for any peptide."),
 ("Reminders","Optional notifications at each dose time. Need to change a day? Swipe a future dose on the calendar to move or skip it, and your schedule carries on."),
 ("Dose increases","Plan your titration once, preview it on a chart, and Nexdose moves you up to the next dose on schedule. <span class=tag>Plus</span>"),
 ("Weight and body stats","Log weigh-ins and watch a chart build, with a goal and optional body fat and muscle. With Plus, weight can also come in from Apple Health."),
 ("Progress photos","Add a photo now and then to see a slideshow of them all, compare two side by side, and share a before-and-after if you choose. Photos stay behind your app lock and never appear in notifications or widgets."),
 ("Levels","See a half-life graph of your estimated levels between shots, with an example graph to show how it works. <span class=tag>Plus</span>"),
 ("Supply tracking","See what's left in each pen or vial at a glance, with support for 60 and 80 click pens and reorder reminders on your calendar. <span class=tag>Plus</span>"),
 ("Reports for your provider","Choose what goes in a clean PDF report: weight and body composition, levels, supply, photos and badges, with your full shot history at the end. <span class=tag>Plus</span> Or export a CSV file for free."),
 ("Easy to read","Larger text fits throughout the app, long names show in full, and light mode is easier on the eyes."),
]
feat_html = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t,d in features)
body = f'''
<section class="hero dark"><div class="wrap">
<h1>Track every dose.<br>Rotate every site.</h1>
<p class="lead">Nexdose puts your weekly GLP-1 shot and other injections on a simple, private calendar. Schedule it once and Nexdose remembers: it reminds you, logs each shot in one tap, and shows where to inject next.</p>
<ul class="badges"><li>No account</li><li>No ads</li><li>No subscription</li><li>Your data stays on your iPhone</li></ul>
<a class="btn" href="{store_link('website')}">Download on the App Store</a>
<p class="note">Free for iPhone. Works with semaglutide (Wegovy, Ozempic), tirzepatide (Mounjaro, Zepbound) and other injections.</p>
<picture class="hero-img"><source srcset="assets/shots/hero.webp" type="image/webp"><img src="assets/shots/hero.jpg" alt="Five Nexdose screens: calendar, all peptides, Levels, weight log and peptide supply" width="1376" height="628"></picture>
</div></section>

<section><div class="wrap">
<h2>New: Today, weigh-ins and progress photos</h2>
<p class="section-intro">Nexdose now opens on <strong>Today</strong>: your next shot and site, your journey with your latest photo, your latest badges and a helpful tip, with your calendar and Shot List one tap away. Turn on weight tracking to log weigh-ins against your own goal, and add a progress photo now and then. Nexdose plays them as a slideshow, lines them up side by side, and makes a before-and-after you can share, only if you choose to.</p>
<p class="section-intro"><strong>Your photos stay yours.</strong> They're stored on your iPhone behind your app lock, never shown in notifications or widgets, and never sent to us. Back them up to your own private iCloud if you like. No account, ever.</p>
<p class="section-intro">And it's still a logbook that cheers you on, with badges for streaks, doses logged, on-time shots and site rotation in your Trophy case.</p>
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
<h2>Free to use. Plus is yours to keep.</h2>
<p class="section-intro">The core app is free with no ads. Nexdose Plus adds advanced features for a one-time $14.99, shared with your family through Family Sharing. Never a subscription.</p>
<a class="btn secondary" href="plus/">Compare Free and Plus</a>
</div></section>

<section id="get"><div class="wrap" style="text-align:center">
<h2>Get Nexdose</h2>
<p class="section-intro" style="margin-left:auto;margin-right:auto">Free on iPhone, with an Apple Watch app. Requires iOS 18 or later.</p>
<a class="btn" href="{store_link('website')}">Download on the App Store</a>
<p class="note">Questions? Visit <a href="support/">Support</a> or email <a href="mailto:contact@nexdose.app">contact@nexdose.app</a>.</p>
</div></section>
'''
write("", render("", "Nexdose: Simple, Private GLP-1 Shot Tracker for iPhone",
 "Schedule your weekly GLP-1 shot once and Nexdose remembers: a calendar, reminders, one-tap logging, site rotation and reports. No account, no ads, no subscription.", body, ld))
