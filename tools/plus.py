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
 ("Optional habit reminders for Water, Protein and Move",1,1),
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
<p class="lead">Free to start. Plus when you want more. Scheduling, reminders, one-tap logging, check-ins, notes and symptoms are free, with no ads and no account. Plus adds the Levels graph, cycles and dose-up plans, supply tracking, a PDF report for your care team, weight import and a detailed body map.</p>
<a class="btn" href="{store_link('web-plus')}">Get Nexdose free</a>
<p class="note">Already have Plus? If you bought it, redeemed a code for it, or first installed Nexdose before November 25, 2026, you keep it.</p>
</div></section>
<section id="plans"><div class="wrap plus-grid">
<div class="prose">
<h2>Choose your plan</h2>
<div class="plans">
<div class="card plan"><h3>Annual</h3><p class="price">$34.99 a year</p><p>Free for 7 days, then $34.99 a year.</p></div>
<div class="card plan"><h3>Monthly</h3><p class="price">$5.99 a month</p><p>Billed monthly.</p></div>
<div class="card plan"><h3>Lifetime</h3><p class="price">$59.99 once</p><p>Not a subscription.</p></div>
</div>
<p class="note">Annual and Monthly renew automatically until cancelled. Cancel anytime in Settings at least 24 hours before renewal. The free trial is for new subscribers. Prices are in US dollars and may vary by country.</p>
<a class="btn" href="{store_link('web-plus')}">Try Plus free for 7 days</a>
</div>
<figure class="shot plus-shot"><picture><source srcset="../assets/shots/paywall.webp" type="image/webp"><img src="../assets/shots/paywall.jpg" alt="Nexdose Plus screen: Try Plus free for 7 days, with the Annual, Monthly and Lifetime plans" width="660" height="1280" loading="lazy"></picture><figcaption>Pick a plan inside the app</figcaption></figure>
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
<details><summary>How do I get Plus?</summary><p>Choose a plan from inside the Nexdose app: Annual at $34.99 a year with a 7-day free trial, Monthly at $5.99 a month, or Lifetime at $59.99 once. You'll see the price before you buy, and purchases go through Apple.</p></details>
<details><summary>What happens after the free trial?</summary><p>The Annual plan renews at $34.99 a year unless you cancel at least 24 hours before the trial ends. You can cancel anytime in iPhone Settings &gt; your name &gt; Subscriptions.</p></details>
<details><summary>What's in the care-team report?</summary><p>A 2-page PDF summary for your appointments: your medications, current doses and dose changes, shots logged and on time, side effects, daily check-ins, injection sites, your weight trend and body composition, and space for your own questions. It's your own log, not medical advice. A CSV export of your shots stays free.</p></details>
<details><summary>Can my partner or family use it?</summary><p>Family Sharing isn't available for Plus plans right now, so each person who wants Plus needs their own plan. The free features work for everyone, with no account.</p></details>
<details><summary>I already have Plus. Do I need to subscribe?</summary><p>No. If you bought Plus, redeemed a code for it, or first installed Nexdose before November 25, 2026, you keep it. There's nothing you need to do.</p></details>
<details><summary>What does the Tip Jar do?</summary><p>Nothing extra. Tips of $1.99, $4.99 or $9.99 are an optional way to say thanks and don't unlock anything.</p></details>
<details><summary>Does Plus change my privacy?</summary><p>No. Purchases go through Apple. Nexdose still has no account, no ads and no tracking.</p></details>
</div></section>
'''
write("plus/", render("plus/", "Nexdose Plus: Plans, Care-Team Report, Cycles and More",
 "Nexdose is free to start. Try Plus free for 7 days, then $34.99 a year, or choose Monthly or Lifetime. Plus adds Levels, cycles, dose-up plans, supply tracking and a care-team report.", body))
