from page import render, write, APPSTORE, store_link
rows = [
 ("Today view, calendar and Shot List",1,1),
 ("One-tap logging",1,1),
 ("Scheduling and reminders",1,1),
 ("Simple body map (12 sites)",1,1),
 ("Weight, body fat and waist tracking",1,1),
 ("Progress photos, slideshow and before-and-after",1,1),
 ("CSV export",1,1),
 ("Siri, widgets and Apple Watch",1,1),
 ("Daily check-ins (Water, Protein, Move) with streaks",1,1),
 ("Fat and lean mass, and a touch-and-drag weight chart",1,1),
 ("Notes and symptoms after a shot",1,1),
 ("Light and Dark mode",1,1),
 ("Badges, Trophy case and profile",1,1),
 ("Step-by-step peptide setup",1,1),
 ("Detailed body map (72 sites)",0,1),
 ("Care-team report: a 2-page PDF summary of doses, weight, side effects and check-ins",0,1),
 ("Cycle scheduling (on and off cycles)",0,1),
 ("Weight import from CSV and Apple Health",0,1),
 ("Auto dose-up (titration plans) with a preview chart",0,1),
 ("Supply tracking for pens and vials, with reorder reminders",0,1),
 ("Levels (half-life graph)",0,1),
]
def c(v): return '<span class="check" aria-label="Included">&#10003;</span>' if v else '<span aria-label="Not included">&ndash;</span>'
tr = "".join(f"<tr><td>{n}</td><td>{c(f)}</td><td>{c(p)}</td></tr>" for n,f,p in rows)
body = f'''
<section class="hero"><div class="wrap">
<h1>Nexdose Plus</h1>
<p class="lead">The core of Nexdose is free, with no ads and no account. Plus adds a clear report for your care team, cycles, dose-up plans, supply tracking and Levels.</p>
<a class="btn" href="{store_link('web-plus')}">Get Nexdose free</a>
<p class="note">Installed Nexdose before the Plus update on November 25, 2026? You keep Plus free, for good.</p>
</div></section>
<section class="alt"><div class="wrap plus-grid">
<div class="prose">
<h2>Free and Plus compared</h2>
<table class="compare">
<thead><tr><th>Feature</th><th>Free</th><th>Plus</th></tr></thead>
<tbody>{tr}</tbody>
</table>
</div>
<figure class="shot plus-shot"><picture><source srcset="../assets/shots/report.webp" type="image/webp"><img src="../assets/shots/report.jpg" alt="Nexdose care-team report: page one with questions for your care team, medications, shots, side effects and daily check-ins, and page two with injection sites, weight and body composition, using a sample name" width="660" height="1434" loading="lazy"></picture><figcaption>The care-team report (sample)</figcaption></figure>
</div></section>
<section><div class="wrap prose">
<h2>Questions about Plus</h2>
<details><summary>How do I get Plus?</summary><p>Upgrade from inside the Nexdose app. You'll see what's included and the current price before you buy, and purchases go through Apple.</p></details>
<details><summary>What's in the care-team report?</summary><p>A 2-page PDF summary for your appointments: your medications, current doses and dose changes, shots logged and on time, side effects, daily check-ins, injection sites, your weight trend and body composition, and space for your own questions. It's your own log, not medical advice. A CSV export of your shots stays free.</p></details>
<details><summary>Can my partner or family use it?</summary><p>Yes. Plus works with Apple Family Sharing, so everyone in your family group gets it.</p></details>
<details><summary>I installed Nexdose at launch. Do I need to buy Plus?</summary><p>No. Everyone who installed Nexdose before the Plus update on November 25, 2026 keeps Plus free, as a thank-you.</p></details>
<details><summary>What does the Tip Jar do?</summary><p>Nothing extra. Tips of $1.99, $4.99 or $9.99 are an optional way to say thanks and don't unlock anything.</p></details>
<details><summary>Does Plus change my privacy?</summary><p>No. Purchases go through Apple. Nexdose still has no account, no ads and no tracking.</p></details>
</div></section>
'''
write("plus/", render("plus/", "Nexdose Plus: Care-Team Report, Cycles, Dose-Up and More",
 "Compare Nexdose Free and Plus. The core GLP-1 tracker is free. Plus adds a 2-page care-team report, cycles, dose-up plans, supply tracking and Levels.", body))
