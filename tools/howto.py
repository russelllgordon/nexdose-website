from page import render, write
body = '''
<section><div class="wrap prose">
<h1>How to use Nexdose</h1>
<p class="section-intro">Short guides for setting up your shots and getting the most from Nexdose. Features marked <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a> are part of <a href="../plus/">Nexdose Plus</a>. Everything else is free.</p>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>
<li><a href="#today">Start on Today</a></li>
<li><a href="#add">Add your first shot</a></li>
<li><a href="#pill">Add a pill</a></li>
<li><a href="#schedule">Set a schedule</a></li>
<li><a href="#log">Log a shot</a></li>
<li><a href="#move">Move or skip a dose</a></li>
<li><a href="#rotate">Rotate injection sites</a></li>
<li><a href="#badges">Badges and your Trophy case</a></li>
<li><a href="#checkins">Daily check-ins and streaks</a></li>
<li><a href="#reminders">Turn on reminders</a></li>
<li><a href="#weight">Track weight, fat and lean mass</a></li>
<li><a href="#photos">Progress photos</a></li>
<li><a href="#export">Share a report with your care team</a></li>
<li><a href="#sync">Sync, lock and Light mode</a></li>
<li><a href="#plus">Plus features: dose-up, supply and Levels</a></li>
</ul></nav>

<h2 id="today">Start on Today</h2>
<p>Nexdose opens on <strong>Today</strong>. It shows your next shot and where to inject it, your Water, Protein and Move check-ins, and your journey card with your weight change, how much of it is fat and how much is lean mass, and your latest photo. Tap the <strong>&times;</strong> on the journey card to hide it when you don't need it.</p>
<p>Your calendar and the <strong>Shot List</strong> are one tap away. Use the switch next to the <strong>+</strong> button to move between Today, the calendar and the Shot List. The Shot List shows today's shots and upcoming shots together.</p>

<h2 id="add">Add your first shot</h2>
<p>Tap the <strong>+</strong> button and Nexdose walks you through it, one step at a time:</p>
<ol>
<li><strong>Goal:</strong> name the peptide or medicine and choose what you're taking it for.</li>
<li><strong>Schedule:</strong> choose how often you take it (see below).</li>
<li><strong>Cycle:</strong> set on and off cycles, or skip this step <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a>.</li>
<li><strong>Injection sites:</strong> choose the areas you use, or turn site tracking off for this peptide.</li>
<li><strong>Extras:</strong> anything else you'd like to add. These are optional.</li>
</ol>
<p>To change it later, open the <strong>All Peptides</strong> page. Each row shows the goal, schedule, cycle, sites and supply, and editing uses the same pages as setup, one for each part.</p>
<p>On the calendar, the <strong>+</strong> button opens the same steps. On a past day, it also lets you log a shot you took earlier.</p>

<h2 id="pill">Add a pill</h2>
<p>Tap the <strong>+</strong> button. The first step asks <strong>Shot or pill?</strong> Choose <strong>Pill</strong>, name it (for example, the Wegovy&reg; pill), and set the dose. A pill starts as once a day in mg, and weekly, custom and as-needed schedules work too. Pills skip the injection-site and pen or vial steps, so setup is quick. Pill tracking is free.</p>
<p>Shots and pills share Today, the calendar and your history. If you only take pills, Today shows <strong>Today's Pills</strong>. To log one with your voice, say &ldquo;Log a pill in Nexdose&rdquo; and Siri asks which one.</p>
<figure class="shot" style="max-width:260px"><picture><source srcset="../assets/shots/pill-setup.webp" type="image/webp"><img src="../assets/shots/pill-setup.jpg" alt="Add Pill screen: Shot or pill? with Pill selected, the name GLP-1 Pill, a 25 mg dose, and Log today's pill now" width="660" height="1380" loading="lazy"></picture><figcaption>Choose Pill when you add a medication</figcaption></figure>
<p>The Nexdose widget lists pills alongside shots, so you can tap the check to log either one from your Home Screen. You can log a pill from your Apple Watch too.</p>
<figure class="shot" style="max-width:360px"><picture><source srcset="../assets/shots/widget-pill.webp" type="image/webp"><img src="../assets/shots/widget-pill.jpg" alt="Nexdose Home Screen widget listing next doses: a GLP-1 pill and a GLP-1 shot due at 8:00 AM with check buttons" width="660" height="358" loading="lazy"></picture><figcaption>Shots and pills in the widget</figcaption></figure>

<h2 id="schedule">Set a schedule</h2>
<p>Choose <strong>Daily</strong>, <strong>Weekly</strong>, <strong>Monthly</strong>, <strong>Every weekday</strong> or <strong>Custom</strong>. The day of the week comes from the <strong>First Dose</strong> date you pick, so for a weekly GLP-1 shot, set it to the day you inject. A <strong>Repeats on</strong> summary updates as you go, so you can check the schedule before you save.</p>
<ul>
<li><strong>Already mid-cycle?</strong> Pick the day you took the first dose of this cycle as the start date, and Nexdose works out where you are.</li>
<li><strong>More than one dose a day?</strong> Set Doses per day to 2 or 3 and choose a time for each.</li>
</ul>

<h2 id="log">Log a shot</h2>
<p>On Today or in the Shot List, tap a shot that's due. Want a different site? Tap the body picture on its row first. Missed logging one? Tap a past day on the calendar and log it there.</p>
<p>You can also log without opening the app:</p>
<ul>
<li><strong>Widgets:</strong> add the Nexdose widget to your Home Screen or Lock Screen, then tap the check.</li>
<li><strong>Apple Watch:</strong> open Nexdose on your watch and tap the check. The watch-face complication shows your next shot.</li>
<li><strong>Siri:</strong> ask Siri to log your shot in Nexdose.</li>
</ul>
<p>Doses that aren't due yet are greyed out, so you can't log one early by accident. Logged by mistake? Tap <strong>Undo</strong> in the message that appears.</p>

<h2 id="move">Move or skip a dose</h2>
<p>On the calendar, open a future day and swipe a dose to move it to another day or skip it. You can move just that one shot, or move the whole cycle with it. In the Shot List, swipe right on a due shot and choose <strong>Move</strong> to pick a new date and time for just that dose, or skip it if you missed it. You can also press and hold a due shot for <strong>Edit</strong>, <strong>Move or skip</strong>, and <strong>Remove</strong>. Your regular schedule carries on unchanged.</p>

<h2 id="rotate">Rotate injection sites</h2>
<p>Nexdose suggests your next site on a body map and shows which areas you've used recently. Free includes a simple map with 12 sites, and Plus adds a detailed map with 72 <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a>. Each site area shows a small body map with its zones highlighted, so it's easy to see what you're choosing. Don't need sites for a peptide? Turn site tracking off for just that one, or turn site rotation off for the whole app in Settings.</p>

<h2 id="badges">Badges and your Trophy case</h2>
<p>Nexdose celebrates your consistency with badges for streaks, doses logged, time with Nexdose, on-time shots, site rotation and more. When you reach a milestone, a small banner lets you know.</p>
<p>To see everything you've earned, tap the circle at the top of <strong>Today</strong> to open your Trophy case. You can add a photo or choose an avatar, and add a nickname. It all stays on your phone, with no account.</p>

<h2 id="checkins">Daily check-ins and streaks</h2>
<p>On Today, tap <strong>Water</strong>, <strong>Protein</strong> and <strong>Move</strong> once a day when you've done them. Each one has a row of dots for the week, and your streak grows each day you keep it going, with badges in your Trophy case along the way. There's nothing to count: no grams, no calories. Your check-ins also show up in the care-team report.</p>
<p><strong>Want a nudge?</strong> Turn on <strong>Settings &gt; Daily check-in &gt; Remind me</strong>. It's off until you turn it on. One reminder covers Water, Protein and Move. Choose hourly, every 2 or 3 hours, or 1 to 4 times a day, and the hours it can come. Once you've tapped every habit, it stays quiet until tomorrow.</p>
<figure class="shot" style="max-width:300px"><picture><source srcset="../assets/shots/remind-me.webp" type="image/webp"><img src="../assets/shots/remind-me.jpg" alt="Daily check-in settings with Water, Protein, Move and Remind me turned on, 3 times a day from 9:00 AM until 8:00 PM" width="660" height="835" loading="lazy"></picture><figcaption>Settings &gt; Daily check-in &gt; Remind me</figcaption></figure>

<h2 id="reminders">Turn on reminders</h2>
<p>Turn on <strong>Remind me at each dose time</strong> in a peptide's schedule. If reminders don't appear, check iPhone Settings &gt; Notifications &gt; Nexdose.</p>

<h2 id="weight">Track weight, fat and lean mass</h2>
<p>Turn on <strong>Track weight</strong> in Settings. Then log your weigh-ins and watch a chart build over 1M, 3M, 6M, 1Y or All. Set a goal if you like, and add body fat and your waist if you track them.</p>
<ul>
<li><strong>Fat and lean mass:</strong> when you log body fat, Nexdose works out your lean mass (your weight minus fat, unless your scale gives it) and shows how each has changed since you started. Switch the chart between Weight, Fat, Lean mass and Waist.</li>
<li><strong>See any day:</strong> touch and drag across the chart to see the numbers for that day.</li>
<li><strong>On Today:</strong> your journey card shows your change so far, split into fat and lean.</li>
</ul>
<p>With Plus, weight can come in from Apple Health, and you can import past weights from a CSV file <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a>.</p>

<h2 id="photos">Progress photos</h2>
<p>Add a progress photo now and then from the <strong>Weight</strong> page or the <strong>Photos</strong> link in your Trophy case. Choose one from your library or take one with the camera. After you log a weigh-in, a card on Today offers to add a photo too.</p>
<ul>
<li><strong>Slideshow:</strong> watch all your photos play as a slideshow.</li>
<li><strong>Side by side:</strong> compare two photos next to each other.</li>
<li><strong>Share a before-and-after:</strong> share it if you want to, or save all your photos to your library. Nothing leaves the app unless you choose.</li>
</ul>
<p><strong>Private by design.</strong> Your photos stay behind your app lock. They never appear in notifications or widgets, and they're never sent to us. With iCloud backup on, they back up to your own private iCloud, so they're safe if you change phones.</p>

<h2 id="export">Share a report with your care team</h2>
<p>Open the menu and choose <strong>Export</strong>.</p>
<ul>
<li><strong>Care-team report</strong> <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a>: a clear 2-page PDF summary. Page one has your questions for your care team, each medication with its schedule, current dose and dose changes, your shots logged and on time, side effects, and your daily check-ins. Page two has your injection sites, weight trend and body composition.</li>
<li><strong>CSV file</strong> (free): a spreadsheet of your shots.</li>
</ul>
<p>Notes and symptoms you log after a shot are free, and they're what fills in the side effects in the report. Share the report with your care team or save it to Files. It's your own log, not medical advice.</p>

<h2 id="sync">Sync, lock and Light mode</h2>
<ul>
<li><strong>Light or dark:</strong> Nexdose has a clean white Light mode and a Dark mode.</li>
<li><strong>iCloud sync:</strong> if you're signed in to iCloud with iCloud turned on for Nexdose, your data syncs through your own private iCloud account.</li>
<li><strong>Face ID lock:</strong> lock Nexdose with Face ID or your passcode in Settings. The lock covers your progress photos too.</li>
<li><strong>Background:</strong> pick a color, make your own, or use one of your photos.</li>
</ul>

<h2 id="plus">Plus features <a class="tag" href="../plus/" title="Part of Nexdose Plus">Plus</a></h2>
<p>These come with <a href="../plus/">Nexdose Plus</a>. <a href="../plus/">See what&rsquo;s included and how to get it</a>.</p>
<h3>Auto dose-up (titration)</h3>
<p>Plan your dose increases once, for example a few weeks at each step, and Nexdose moves you up to the next dose on schedule. A preview chart shows the whole plan, and quick <strong>+</strong> and <strong>&minus;</strong> buttons adjust each step.</p>
<h3>Supply tracking</h3>
<p>Enter what's in each pen or vial, and Nexdose counts down as you log. Supply cards show what's left with a progress bar. Click pens with 60 or 80 clicks are supported, with optional priming counted in. Reorder and new pen or vial reminders show up on your calendar.</p>
<h3>Levels</h3>
<p>A half-life graph shows your estimated levels between shots, and an example graph shows how it works before you start. It is an estimate for your own reference, not medical advice.</p>
<h3>Cycles</h3>
<p>Set on and off cycles, such as days on and days off or weeks on and weeks off, once, and Nexdose follows them.</p>

<p class="note">Wegovy&reg; is a registered trademark of Novo Nordisk A/S. Nexdose is an independent app and is not affiliated with, sponsored by or endorsed by Novo Nordisk.</p>
<p class="note">Still stuck? Visit <a href="../support/">Support</a> or email <a href="mailto:support@nexdose.app">support@nexdose.app</a>.</p>
</div></section>
'''
write("how-to/", render("how-to/", "How to Use Nexdose: Setup, Logging, Schedules and More",
 "Step-by-step guides for Nexdose: start on Today, add a shot, set a weekly GLP-1 schedule, log from widgets, Watch or Siri, rotate sites, track weight, fat and lean mass, check-ins and progress photos, share a care-team report, and use Plus features.", body))
