"""Russipes: Russ's 12 high-protein smoothies. Recipe data lives in recipe_cards.py (same text as the printable cards).
Rules: no health or results claims, no brands, macros labelled as estimates, Performance Stack left off (Russ 2026-12-08)."""
import json
from page import render, write, store_link, more_from, SITE, signup_band
from recipe_cards import R, STEPS

SLUG = "protein-smoothie-recipes/"
PDF = "../assets/printables/russipes-recipe-cards.pdf"
PAGE_STORY = {}


def card(n, r):
    aka = f' <span class="r-aka">{r["aka"]}</span>' if r["aka"] else ""
    kcal, p, c, f = r["m"]
    mnote = f'<p class="note">Macros {r["mnote"]}.</p>' if r.get("mnote") else ""
    ing = "".join(f"<li>{i}</li>" for i in r["ing"])
    tip = f'<p class="r-tip"><strong>Tip:</strong> {r["tip"]}</p>' if r.get("tip") else ""
    return f'''<article class="recipe" id="{r["slug"]}">
<picture><source srcset="../assets/russipies/{r["slug"]}.webp" type="image/webp"><img src="../assets/russipies/{r["slug"]}.jpg" alt="{r["name"]} protein smoothie in a tall glass" width="640" height="640" loading="lazy"></picture>
<div class="r-body">
<p class="r-num">Russipe no. {n}</p>
<h3>{r["name"]}{aka}</h3>
<p class="r-story">{r.get("long", r["story"])}</p>
<ul class="macros" aria-label="Estimated macros per smoothie"><li><strong>~{kcal}</strong> kcal</li><li class="p"><strong>{p} g</strong> protein</li><li><strong>{c} g</strong> carbs</li><li><strong>{f} g</strong> fat</li></ul>
{mnote}<h4>Ingredients</h4><ul class="r-ing">{ing}</ul>{tip}
</div></article>'''


cards = "".join(card(i, r) for i, r in enumerate(R, 1))
jump = " &middot; ".join(f'<a href="#{r["slug"]}">{r["name"]}</a>' for r in R)
STEP_IDS = [f"step-{i}" for i in range(1, len(STEPS) + 1)]
steps = "".join(f'<li id="{sid}">{s}</li>' for sid, s in zip(STEP_IDS, STEPS))


def how_to(r):
    """Recipe steps for the JSON-LD: the shared blend steps, named, linked to their spot on the page, with the recipe photo."""
    img = f"{SITE}/assets/russipies/{r['slug']}.jpg"
    return [{"@type": "HowToStep", "name": s.split(":", 1)[0], "text": s, "url": f"{SITE}/{SLUG}#{sid}", "image": img}
            for sid, s in zip(STEP_IDS, STEPS)]


def keywords(r):
    words = [f'{r["name"]} protein smoothie', "high protein smoothie", "protein shake", "40 grams protein"]
    if r["aka"]:
        words.insert(1, r["aka"].strip("\u201c\u201d") + " smoothie")
    return ", ".join(words)

body = f'''
<section><div class="wrap">
<h1 class="page-h1">Russipes: 12 high-protein smoothies</h1>
<p class="lead page-lead">Every Russipe started with a story: my dad&rsquo;s Banana Drink, my mom&rsquo;s Rice Milk, a banana-and-PBJ save from when my kids were little. These are the 12 high-protein smoothies I actually make, each with over 40 grams of protein.</p>
<p><a class="btn" href="{PDF}" download>Download the printable recipe cards</a></p>
<p class="note">Free PDF, 12 cards, two to a page. No sign-up, no email.</p>
<p class="r-jump">{jump}</p>
</div></section>

<section class="alt"><div class="wrap">
<h2>How I blend every one</h2>
<ol class="r-steps">{steps}</ol>
<p class="note">Each recipe makes one smoothie. I use a vanilla protein powder because vanilla goes with almost every flavor, and chocolate for the chocolate ones.</p>
<h3 style="margin-top:28px">Make it yours</h3>
<ul class="r-steps">
<li><strong>Frozen fruit beats ice.</strong> Whenever I can, I use frozen fruit instead of ice cubes for more flavor.</li>
<li><strong>Want a yogurty taste?</strong> I sometimes add &frac12; cup of plain Greek yogurt. It adds protein, and Greek yogurt with live cultures sits well with me.</li>
<li><strong>Need it sweeter?</strong> I use unsweetened oat milk, so for a shake-style Russipe I add 2 to 4 tablespoons of a coffee creamer with simple ingredients.</li>
<li><strong>Fruit smoothie?</strong> There I use a little honey instead of creamer.</li>
</ul>
<p class="note">The macros don't include add-ins.</p>
<h3 id="what-i-use" style="margin-top:28px">What I use</h3>
<p>People ask, so here&rsquo;s what&rsquo;s in my pantry. I buy all three at Costco, and they&rsquo;re on Amazon too. Any protein powder and collagen you like will work.</p>
<div class="use-grid">
<div class="use-item"><a href="https://www.amazon.com/dp/B000GIQT3I" rel="nofollow noopener"><picture><source srcset="../assets/what-i-use/whey-vanilla.webp" type="image/webp"><img src="../assets/what-i-use/whey-vanilla.jpg" alt="Russ&rsquo;s bag of Optimum Nutrition Gold Standard 100% Whey in Vanilla Ice Cream" width="480" height="600" loading="lazy"></picture></a>
<p><strong><a href="https://www.amazon.com/dp/B000GIQT3I" rel="nofollow noopener">Optimum Nutrition Gold Standard 100% Whey, Vanilla Ice Cream</a></strong><br>My favorite. It mixes with almost everything.</p></div>
<div class="use-item"><a href="https://www.amazon.com/dp/B000GIQT2O" rel="nofollow noopener"><picture><source srcset="../assets/what-i-use/whey-chocolate.webp" type="image/webp"><img src="../assets/what-i-use/whey-chocolate.jpg" alt="Russ&rsquo;s bag of Optimum Nutrition Gold Standard 100% Whey in Extreme Milk Chocolate" width="480" height="600" loading="lazy"></picture></a>
<p><strong><a href="https://www.amazon.com/dp/B000GIQT2O" rel="nofollow noopener">Optimum Nutrition Gold Standard 100% Whey, Extreme Milk Chocolate</a></strong><br>What I use for the chocolate Russipes, though I&rsquo;m still looking for a better-tasting chocolate.</p></div>
<div class="use-item"><a href="https://www.amazon.com/dp/B09QV3XG8B" rel="nofollow noopener"><picture><source srcset="../assets/what-i-use/collagen.webp" type="image/webp"><img src="../assets/what-i-use/collagen.jpg" alt="Russ&rsquo;s tub of Vital Proteins Collagen Peptides, unflavored" width="480" height="600" loading="lazy"></picture></a>
<p><strong><a href="https://www.amazon.com/dp/B09QV3XG8B" rel="nofollow noopener">Vital Proteins Collagen Peptides, Unflavored</a></strong><br>The collagen in the recipes.</p></div>
</div>
<p class="note">These are plain Amazon links. I don&rsquo;t earn any commission from them. Photos are my own.</p>
</div></section>

<section><div class="wrap">
<h2>The recipes</h2>
<div class="recipes">{cards}</div>
</div></section>
{signup_band("russipes", "Get the free printable pack by email", "All 12 Russipe cards and every Nexdose printable in one email, plus new Russipes before they hit the site.")}
<section class="alt"><div class="wrap printables-wrap">
<div class="card printable r-print">
<a href="{PDF}"><picture><source srcset="../assets/printables/russipes-recipe-cards-preview.webp" type="image/webp"><img src="../assets/printables/russipes-recipe-cards-preview.jpg" alt="Preview of the printable Russipes recipe cards: two cards on a letter page, each with a photo, macros and ingredients" width="600" height="776" loading="lazy"></picture></a>
<div><h2>Print them for the kitchen</h2>
<p>All 12 recipes as half-page cards, with the photo, ingredients, blend steps and macros on each. Print on US Letter or A4, cut along the line, and keep them by the blender.</p>
<p><a class="btn secondary" href="{PDF}" download>Download PDF</a></p></div>
</div>
</div></section>

<section><div class="wrap prose">
<h2>Why a shake?</h2>
<p>On a GLP-1, I get full fast, and getting enough protein can feel like more than I can eat. A shake on top of normal food is what makes it doable for me. I wrote more about that, and about <a href="../keep-muscle-on-glp-1/">keeping muscle while losing weight</a>, on its own page.</p>
<h2>About the macros</h2>
<p>The numbers are estimates per smoothie, added up from typical values for each ingredient. They assume a protein powder with about 120 calories and 24 grams of protein per scoop, collagen peptides with about 70 calories and 18 grams of protein per 2 tablespoons, unsweetened oat milk and 2% milk, with no add-ins. When creamer or coconut cream is part of the recipe itself, it's counted, and the note under the macros says so. Your brands will change them, so check your labels.</p>
<h2>Keep track of the rest of your routine</h2>
<p>I built Nexdose to keep my own weekly shot on schedule. It puts your shots on a calendar, reminds you on shot day, and logs your weigh-ins and private progress photos. Free for iPhone, with no account and no ads.</p>
<p><a class="btn" href="{store_link('web-recipes')}">Get Nexdose free</a></p>
<p class="note">These are food ideas from one person's kitchen, not medical or nutrition advice. Ask your care team what's right for you, especially if you have allergies, kidney concerns or a prescribed diet.</p>
<p class="note">Recipe photos are AI-generated.</p>
</div></section>
'''

ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
    {"@type": "ListItem", "position": i, "item": {
        "@type": "Recipe", "name": f'{r["name"]} protein smoothie', "url": f"{SITE}/{SLUG}#{r['slug']}",
        "image": f"{SITE}/assets/russipies/{r['slug']}.jpg", "description": r.get("long", r["story"]),
        "author": {"@type": "Person", "name": "Russell Gordon"}, "recipeCategory": "Smoothie", "recipeCuisine": "American",
        "keywords": keywords(r), "recipeYield": "1 smoothie",
        "totalTime": "PT5M", "recipeIngredient": r["ing"],
        "recipeInstructions": how_to(r),
        "nutrition": {"@type": "NutritionInformation", "calories": f'{r["m"][0]} calories', "proteinContent": f'{r["m"][1]} g',
                      "carbohydrateContent": f'{r["m"][2]} g', "fatContent": f'{r["m"][3]} g'}}}
    for i, r in enumerate(R, 1)]}

body += more_from(SLUG)

write(SLUG.rstrip("/"), render(SLUG,
    "Russipes: 12 High-Protein Smoothie Recipes (Free Printable Cards) | Nexdose",
    "Twelve homemade protein smoothies with 40+ grams of protein each, from Banana con Leche to PB-JB. Exact measurements, estimated macros and free printable recipe cards.",
    body, '<script type="application/ld+json">' + json.dumps(ld) + "</script>\n"))
