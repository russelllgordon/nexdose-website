from page import render, write
from journey import headline, section
LOST, ASOF = headline()
about = f'''
<section><div class="wrap prose">
<h1>Why I created Nexdose</h1>
<figure class="founder"><picture><source srcset="../assets/russ.webp" type="image/webp"><img src="../assets/russ.jpg" alt="Russ, creator of Nexdose" width="560" height="700"></picture><figcaption>Russ, creator of Nexdose</figcaption></figure>
<p>I started my peptide journey with a GLP-1, and I've lost {LOST} so far (as of {ASOF}<!-- from data/russ-journey.csv -->). That's my own experience, and everyone's is different. Along the way I added other peptides, each on its own schedule. Keeping it all straight was the hard part: which shot today, how much, what time, where to inject next, and when a cycle starts and stops.</p>
<p>I tried a bunch of peptide trackers and got frustrated (see below), so I built Nexdose for myself and for family and friends with the same frustrations in managing GLP-1 and other peptide shots. Which means I built it for you too.</p>
{section()}

<h2>What I wanted it to do</h2>
<ul>
<li><strong>"What's today?" at a glance.</strong> I got tired of notes and spreadsheets, so I stopped logging altogether. Now each shot is <a href="../shot-schedule/">scheduled like a calendar event</a>, and logging is one tap. Truly set it, tap it, and forget it.</li>
<li><strong>Remind me.</strong> Life gets busy. Turn on <a href="../how-to/#reminders">reminders</a> and Nexdose tells you when the next dose is due, at the time you choose.</li>
<li><strong>Tell me where to inject next.</strong> Pick your body zones, and Nexdose <a href="../injection-site-rotation/">rotates through them</a> so you're not using the same spot over and over. There's a simple map for a few shots and a detailed one for many (<a href="../plus/">Plus</a>).</li>
<li><strong>Handle cycles for me (<a href="../plus/">Plus</a>).</strong> Many people cycle on and off, like 5 days on and 2 off, or 8 weeks on and 4 off. <a href="../cycle-scheduler/">Tell Nexdose once</a> and never think about it again.</li>
<li><strong>Daily check-ins.</strong> I have a goal for drinking water, prioritizing protein and exercising (moving), and wanted it to track those habits. <a href="../keep-muscle-on-glp-1/">Why these three matter</a>.</li>
<li><strong>Photo-log my journey.</strong> Who doesn't like seeing progress? I wanted it to track my weight loss journey through <a href="../how-to/#photos">images</a> and <a href="../how-to/#weight">weight graphs</a>.</li>
</ul>

<h2>Why I deleted other apps before I even got started</h2>
<p><strong>"Create an account."</strong> I know why apps want this: to market to you. I get it, it's tempting as a developer. But I won't hand over my personal data, so I made sure Nexdose doesn't require your email, doesn't track your data, and doesn't require an account. Your data stays on your iPhone, or in your own private iCloud if you turn on backup.</p>
<p><strong>The basics cost money.</strong> The features I actually needed were behind a paywall. Nexdose's free version has everything you need out of the box, so you don't need the premium version for it to work. <a href="../plus/">Plus</a> adds extras for people who want more.</p>

<h2>I'd like to hear from you</h2>
<p>I want Nexdose to be an app you keep using, so I take every bit of feedback seriously. Send it from inside the app, or email me at <a href="mailto:contact@nexdose.app">contact@nexdose.app</a>.</p>
<p>&mdash; Russ, St. George, Utah</p>
</div></section>
'''
write("about/", render("about/", "About Nexdose: Built by a Peptide User",
 "Why Nexdose exists: a simple, private injection tracker built by a peptide user who was tired of apps that asked too much.", about))
