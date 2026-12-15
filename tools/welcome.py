"""Thank-you page after someone confirms their email (MailerLite double opt-in redirects here). Not in the sitemap, noindex."""
from page import render, write, store_link

body = f'''
<section><div class="wrap prose" style="text-align:center;max-width:640px">
<h1 class="page-h1">You're in. Thanks for confirming!</h1>
<p class="lead">Your free printable pack is on its way to your inbox. If you don't see it in a few minutes, check your Promotions or Spam folder.</p>
<p>Can't wait? Grab them now:</p>
<p><a href="../assets/printables/nexdose-shot-log.pdf">Shot log</a> &middot; <a href="../assets/printables/nexdose-site-rotation-chart.pdf">Site rotation chart</a> &middot; <a href="../assets/printables/russipes-recipe-cards.pdf">12 Russipe cards</a> &middot; <a href="../printable-shot-log/">All printables</a></p>
<h2>Haven't tried Nexdose yet?</h2>
<p>Schedule your doses once and Nexdose remembers: a calendar, reminders and one-tap logging. Free for iPhone, with no account and no ads.</p>
<p><a class="btn" href="{store_link('email-confirmed')}">Get Nexdose free</a></p>
<p class="note">&mdash; Russ</p>
</div></section>
'''

write("welcome", render("welcome/", "You're in! | Nexdose",
    "Thanks for confirming your email. Your free Nexdose printable pack is on its way.",
    body, '<meta name="robots" content="noindex">\n'))
