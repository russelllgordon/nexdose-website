from page import render, write
faq = [
("Reminders aren't showing up.","Check that \"Remind me at each dose time\" is turned on in the peptide's schedule. Then check iPhone Settings &gt; Notifications &gt; Nexdose and make sure notifications are allowed. Focus modes can also hide them."),
("My data isn't syncing between devices.","Sync uses your own private iCloud account. Make sure you're signed in to the same Apple Account on each device and that iCloud is turned on for Nexdose in iPhone Settings &gt; your name &gt; iCloud. We can't see or restore your iCloud data."),
("How do I delete my data?","Delete shots or peptides inside the app. Deleting the app removes the data stored on your device. To also remove iCloud copies, go to iPhone Settings &gt; your name &gt; iCloud &gt; Manage Account Storage &gt; Nexdose, then delete the data."),
("Is Nexdose free?","Yes, it's free to start, with no ads and no account. <a href=\"../plus/\">Nexdose Plus</a> is an optional upgrade for extras like the care-team report, cycles and dose-up plans."),
("I already have Plus. Do I need to subscribe?","No. If you bought Plus, redeemed a code for it, or first installed Nexdose before November 25, 2026, you keep it."),
("What happens after the free trial?","The Annual plan renews at $34.99 a year unless you cancel at least 24 hours before the trial ends. Cancel anytime in iPhone Settings &gt; your name &gt; Subscriptions."),
("Will Nexdose send me habit reminders?","Only if you turn them on. Go to Settings &gt; Daily check-in &gt; Remind me."),
("Can I track pills in Nexdose?","Yes. Choose \"Pill\" when you add a medication, then set the dose and schedule. Pill tracking is free. See <a href=\"../how-to/#pill\">how to add a pill</a>."),
("Can I track a shot and a pill at the same time?","Yes. They share one calendar, and each keeps its own history."),
("Which devices does Nexdose work on?","iPhone with iOS 18 or later. The Apple Watch app needs watchOS 11 or later."),
("Is the calculator medical advice?","No. The calculators only do arithmetic. Always confirm any dose or reconstitution with your healthcare provider."),
("Does Nexdose collect my data?","No. There's no account, no ads and no analytics. Your data stays on your iPhone and, if you choose, your own iCloud. See the <a href=\"../privacy-policy/\">Privacy Policy</a>."),
]
items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)
body = f'''
<section><div class="wrap prose">
<h1>Nexdose Support</h1>
<p>Need help or want to share an idea? Email <a href="mailto:support@nexdose.app"><strong>support@nexdose.app</strong></a> and we'll reply as soon as we can. Including your iPhone model and iOS version helps.</p>
<p>Looking for how to do something, like setting a schedule or logging from your watch? See the <a href="../how-to/">How-to guide</a>.</p>
<h2>Troubleshooting and common questions</h2>
{items}
<h2>Contact us</h2>
<ul>
<li>Help with the app: <a href="mailto:support@nexdose.app">support@nexdose.app</a></li>
<li>Privacy questions or data requests: <a href="mailto:privacy@nexdose.app">privacy@nexdose.app</a></li>
<li>Everything else, including press and partnerships: <a href="mailto:contact@nexdose.app">contact@nexdose.app</a></li>
</ul>
<h2>Medical disclaimer</h2>
<p>Nexdose is a personal tracking tool. It does not diagnose, treat or give medical or dosing advice, and it is not a substitute for a healthcare professional. Always consult your provider about your treatment.</p>
</div></section>
'''
write("support/", render("support/", "Nexdose Support and FAQ",
 "Get help with Nexdose: reminders, iCloud sync, deleting your data, Plus and device requirements. Contact support@nexdose.app.", body))

privacy = '''
<section><div class="wrap prose">
<h1>Nexdose Privacy Policy</h1>
<p>Effective date: December 11, 2026</p>
<p>Nexdose ("the app") is developed by Russell Gordon in St. George, Utah. This policy explains what happens to your information when you use Nexdose.</p>
<h2>The short version</h2>
<p>The app does not collect your data. Nexdose has no accounts, no ads, no analytics, no third-party tracking, and no servers of ours that receive your information. The only personal information we hold is an email address you choose to give us, to write to us or to join our email list on this website.</p>
<h2>Information you enter</h2>
<p>You may enter peptide names, doses, injection sites, dates and times, schedules, notes, and optionally body weight, body fat and muscle, a goal weight, and progress photos. This information is stored on your device so the app can work. We do not receive it, and we cannot see it.</p>
<p>Daily check-ins and badges are stored on your device, and in your private iCloud (key-value storage) if you turn on iCloud backup.</p>
<p>Waist (optional): entered by you or read from Apple Health with your permission. It stays on your device and in your private iCloud if backup is on.</p>
<p>Symptoms and notes you add to a shot are stored the same way.</p>
<h2>iCloud sync (optional)</h2>
<p>If you are signed in to iCloud and iCloud is enabled for Nexdose, your app data is stored in your own private iCloud account using Apple's CloudKit so it can sync between your devices. This data is protected by your Apple ID and is handled under Apple's terms and privacy policy. It is not accessible to us. You can turn this off in iPhone Settings and remove the data from iCloud storage at any time.</p>
<h2>Apple Health (optional)</h2>
<p>If you allow it, Nexdose reads weight, waist, body fat and lean body mass. It never writes to Health. Health data is never used for advertising, shared or sold. You choose what to allow in iPhone Settings &gt; Health &gt; Data Access &amp; Devices &gt; Nexdose, and you can turn it off at any time.</p>
<h2>Progress photos (optional)</h2>
<p>You can add photos with your camera or from your photo library. Progress photos stay on your device, and sync to your private iCloud if you turn on iCloud backup. They sit behind the optional app lock and never appear in notifications or widgets. We cannot see them.</p>
<h2>Face ID</h2>
<p>The optional app lock uses Apple's Face ID or your passcode. Nexdose never sees or stores your face data.</p>
<h2>Purchases</h2>
<p>Apple handles Nexdose Plus and tips. We never receive your payment details.</p>
<h2>Notifications</h2>
<p>If you turn on reminders, Nexdose schedules local notifications on your device. These are created and delivered by your iPhone. No notification data is sent to us.</p>
<h2>Sharing and exports</h2>
<p>Slideshows, before-and-after images, and PDF or CSV exports are made on your device. They go only where you choose to send them.</p>
<h2>Feedback</h2>
<p>If you choose to email us from within the app or at any nexdose.app address, we receive only what you write and the email address you send from. We use it only to reply to you.</p>
<h2 id="email">Email list (optional)</h2>
<p>You can sign up on nexdose.app to get Russipes, printables, challenge emails and Nexdose news by email. Here's what that involves:</p>
<ul>
<li><strong>What we collect:</strong> your email address, which page of the website you signed up on, and the date. The form asks for nothing else: no name, no health, weight or medication questions.</li>
<li><strong>Confirmation:</strong> we send one email asking you to confirm. You're only added once you click the link in it.</li>
<li><strong>Who stores it:</strong> our email service, MailerLite, stores your address and sends the emails for us. MailerLite records whether an email was delivered, opened or clicked, so we can see which emails are useful. We don't use this for advertising.</li>
<li><strong>What we never do:</strong> sell, rent or share your address, or link it to the app. The app still has no account, and nothing you enter in the app is connected to your email address.</li>
<li><strong>Unsubscribe or delete:</strong> every email has an unsubscribe link. To have your address deleted completely, email <a href="mailto:privacy@nexdose.app">privacy@nexdose.app</a> and we'll remove it.</li>
</ul>
<h2>Information we do not collect</h2>
<p>We do not collect your name, email address (unless you write to us or join our email list), location, contacts, device identifiers, advertising identifiers, usage analytics or crash data. We do not sell or share personal information, and we do not track you across other apps or websites.</p>
<h2>Health information</h2>
<p>Nexdose lets you record personal health-related entries such as doses, weight and progress photos. This information stays on your device (and your private iCloud if enabled). It is not shared with us or anyone else. Nexdose does not provide medical advice.</p>
<h2>Data retention and deletion</h2>
<p>Your data remains on your device until you delete it. You can delete shots and peptides in the app, or delete the app to remove local data. To remove iCloud copies, go to iPhone Settings &gt; your name &gt; iCloud &gt; Manage Account Storage &gt; Nexdose.</p>
<h2>This website</h2>
<p>The Nexdose website (nexdose.app) uses Cloudflare Web Analytics to count visits in aggregate, such as page views and which pages are popular. It uses no cookies, does not identify you, and does not track you across other websites. The email signup form sends only what you type to MailerLite and loads no MailerLite scripts or cookies. The Nexdose app itself has no analytics of any kind.</p>
<h2>Children</h2>
<p>Nexdose is intended for adults and is not directed to children under 13. We do not knowingly collect information from children.</p>
<h2>Changes to this policy</h2>
<p>If this policy changes, we will update the effective date above. Material changes will be reflected in the app's next update.</p>
<h2>Contact</h2>
<p>Questions about privacy? Email <a href="mailto:privacy@nexdose.app"><strong>privacy@nexdose.app</strong></a>.</p>
</div></section>
'''
write("privacy-policy/", render("privacy-policy/", "Nexdose Privacy Policy",
 "Nexdose collects no data: no accounts, ads, analytics or tracking. Your entries stay on your device and, optionally, your private iCloud.", privacy))
