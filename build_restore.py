#!/usr/bin/env python3
"""恢复鲜食三页，接入新的文章矩阵导航。"""
import os

NAV = '''<header class="site-head">
  <div class="head-inner">
    <a class="logo" href="/">Pet<span>zo</span></a>
    <nav class="site-nav">
      <a href="/fresh-dog-food-cost/">Costs</a>
      <a href="/small-dog-feeding/">Feeding</a>
      <a href="/how-much-to-feed-a-cat/">Cats</a>
      <a href="/the-farmers-dog-vs-ollie/">Compare</a>
    </nav>
  </div>
</header>'''

FOOT = '''<footer>
  <div class="foot-inner">
    <div class="col"><b>Petzo</b><span>Cost and feeding research for pet owners in the US, UK, Canada and Australia.</span></div>
    <div class="col"><b>Guides</b><a href="/fresh-dog-food-cost/">Fresh food costs</a><a href="/the-farmers-dog-vs-ollie/">Brand comparison</a><a href="/switching-to-fresh-food/">Switching guide</a></div>
    <div class="col"><b>Breeds &amp; feeding</b><a href="/small-dog-feeding/">Small dogs</a><a href="/how-much-to-feed-a-cat/">Cats</a><a href="/golden-retriever-weight/">Golden Retriever</a><a href="/labrador-appetite/">Labrador</a><a href="/border-collie-exercise/">Border Collie</a><a href="/french-bulldog-heat/">French Bulldog</a><a href="/dachshund-jumping/">Dachshund</a><a href="/maine-coon-size/">Maine Coon</a></div>
  </div>
  <div class="foot-note">Petzo publishes general cost and behaviour information, not veterinary advice. For anything relating to your pet's health, speak to your vet.</div>
</footer>'''

def page(slug, title, desc, crumbs, h1, dek, read, body, cards):
    cardhtml='<div class="cards">'+''.join(
        f'<a class="card" href="{u}"><div class="k">{k}</div><div class="t">{t}</div><div class="d">{d}</div></a>'
        for k,t,d,u in cards)+'</div>'
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://petzo.xyz/{slug}/">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<link rel="stylesheet" href="/style.css">
</head>
<body>
{NAV}
<main>
  <div class="crumbs"><a href="/">Home</a><span>/</span>{crumbs}</div>
  <h1>{h1}</h1>
  <p class="dek">{dek}</p>
  <div class="byline"><span>Updated 4 December 2026</span><span class="dot">·</span><span>Traced to published rates</span><span class="dot">·</span><span>{read}</span></div>
{body}
  <h2>Where to go next</h2>
{cardhtml}
  <p class="disclosure">Petzo earns a commission if you subscribe through links on this site. That does not change what you pay. Figures may differ at checkout — the checkout is always authoritative.</p>
</main>
{FOOT}
</body>
</html>
'''
    os.makedirs(slug,exist_ok=True)
    open(f'{slug}/index.html','w',encoding='utf-8').write(html)
    print('restored',slug,len(html),'bytes')

page(
 'fresh-dog-food-cost',
 'Fresh Dog Food Cost: Prices at Every Weight',
 'Monthly fresh food cost from 3 lb to 100 lb, traced to published brand rates — plus why the price per pound falls as the dog gets bigger.',
 'Costs',
 'What fresh dog food costs at every weight',
 'The brands price in a questionnaire, so there is no public price list. Here is the one assembled from published rates and quoted orders.',
 '8 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>A small dog costs about <strong>$85 a month</strong> on fresh food; a 45 lb dog about <strong>$235–265</strong>; a 100 lb dog approaches <strong>$400</strong>. The total rises with size, but the <em>price per pound</em> falls — packaging and delivery are fixed costs spread over more food.</p>
  </div>

  <h2>The price table</h2>
  <div class="table-wrap">
    <table>
      <thead><tr><th>Dog weight</th><th>The Farmer's Dog</th><th>Ollie</th><th>PetPlate</th><th>Kibble, for scale</th></tr></thead>
      <tbody>
        <tr><td><strong>3 lb</strong></td><td class="num">—</td><td class="num">$85/mo</td><td class="num">—</td><td class="num">~$12/mo</td></tr>
        <tr><td><strong>20 lb</strong></td><td class="num">—</td><td class="num">—</td><td class="num">—</td><td class="num">$34/mo</td></tr>
        <tr><td><strong>35 lb</strong></td><td class="num">$214–257/mo</td><td class="num">—</td><td class="num">—</td><td class="num">—</td></tr>
        <tr><td><strong>45 lb</strong></td><td class="num">$235–265/mo*</td><td class="num">$261/mo</td><td class="num">$235/mo*</td><td class="num">$60–75/mo</td></tr>
        <tr><td><strong>72 lb</strong></td><td class="num">$324/mo</td><td class="num">$365/mo</td><td class="num">$375/mo</td><td class="num">—</td></tr>
        <tr><td><strong>100 lb</strong></td><td class="num">—</td><td class="num">$393/mo</td><td class="num">—</td><td class="num">—</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Sources: Ollie's published daily rates ($2.84 at 3 lb, $8.70 at 45 lb, $13.10 at 100 lb); a 72 lb two-week order priced at $151.17 (The Farmer's Dog), $170.38 (Ollie) and from $175 (PetPlate); The Farmer's Dog quoted at $50–60 a week for a 35 lb dog. *Interpolated between published points.</p>

  <div class="note">
    <span class="h">The number that matters</span>
    <p>Cost per pound per day falls as the dog grows: Ollie's figures work out to about $0.28/lb/day at 3 lb and $0.13 at 100 lb. Packaging and cold-chain delivery are fixed per order, so a bigger dog spreads them over more food. This is why the giant-breed total sounds scarier while the unit price is actually lower.</p>
  </div>

  <h2>Why it costs 2 to 7 times kibble</h2>
  <p>Mostly water. Fresh food is roughly 75% moisture, kibble around 10%. For every 100 calories you buy, a fresh pack carries several times the weight — and you pay to chill, portion, insulate and ship that water. Measured per calorie, fresh food sits close to canned food, not far above it.</p>

  <h2>Where the prices come from</h2>
  <p>US figures are from The Farmer's Dog, Ollie and PetPlate, converted to a 30-day month. UK figures use Butternut Box, which quotes per day. Australian brands such as Lyka price on the same daily basis. Prices moved twice in 2026 across the major brands, so these are rechecked quarterly.</p>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Why is there no official price list?</summary><p>The brands price after a questionnaire about weight, age and activity. The figure you see is yours, so nothing resembling a public rate card exists. The table above is assembled from their published daily rates and quoted orders.</p></details>
    <details><summary>Do first-box discounts count?</summary><p>No. First boxes are commonly 50–60% off. Every figure here is the recurring subscription price, which is what you pay from box two onwards.</p></details>
    <details><summary>Is fresh food cheaper for a big dog?</summary><p>Cheapest per pound, yes — the fixed delivery cost is spread further. The monthly total is still highest simply because the dog eats more.</p></details>
  </div>
 ''',
 [("Compare","The Farmer's Dog vs Ollie","Same dog, same fortnight: $151.17 against $170.38.",'/the-farmers-dog-vs-ollie/'),
  ('Breeds','Why Golden Retrievers gain weight at two','The 20% energy drop nobody adjusts for.','/golden-retriever-weight/'),
  ("Myths","Why the bag's feeding chart is too high","Four built-in reasons, straight from AAFCO.","/why-food-bag-overfeeds/")]
)

page(
 'the-farmers-dog-vs-ollie',
 "The Farmer's Dog vs Ollie: Same Dog, Same Fortnight",
 'A 72 lb dog, two weeks, two brands: $151.17 against $170.38. What the 13% difference buys, and the terms that decide the real bill.',
 'Compare',
 "The Farmer's Dog vs Ollie",
 'Two brands, one identical order, one clear price gap. The rest of the difference is in portions, freezer space and how easy it is to cancel.',
 '7 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>For the same 72 lb dog over the same two weeks, <strong>The Farmer's Dog quoted $151.17</strong> and <strong>Ollie quoted $170.38</strong> — a difference of about <strong>13%</strong>. Neither is "better value" in the abstract; the cheaper one asks for more freezer space and offers fewer recipes per order.</p>
  </div>

  <h2>The same order, priced twice</h2>
  <div class="table-wrap">
    <table>
      <thead><tr><th></th><th>The Farmer's Dog</th><th>Ollie</th></tr></thead>
      <tbody>
        <tr><td>72 lb dog, two weeks</td><td class="num">$151.17</td><td class="num">$170.38</td></tr>
        <tr><td>Difference</td><td class="num">baseline</td><td class="num">+$19.21 (13%)</td></tr>
        <tr><td>Recipes per order</td><td class="num">up to 3</td><td class="num">more</td></tr>
        <tr><td>Freezer space needed</td><td class="num">more</td><td class="num">less</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Quoted two-week orders for the same dog, converted to a 30-day month elsewhere on this site. Introductory discounts are excluded. Formulations and pricing change, so treat these as a snapshot, not a permanent ranking.</p>

  <h2>What the 13% actually buys</h2>
  <p>Price is only part of the decision. The Farmer's Dog ships a larger volume of food for the same calories, which means more freezer space and more portioning. Ollie's higher price comes with a wider recipe choice and a smaller frozen footprint. For a household with a full freezer, the cheaper option may cost more in storage.</p>

  <div class="note">
    <span class="h">How to compare any two brands</span>
    <p>Use the same dog, the same delivery interval, and the recurring price rather than the first-box discount. Then compare cost per 1,000 kcal rather than cost per pound — fresh foods differ in moisture content, and pound-for-pound comparisons reward whichever brand adds more water.</p>
  </div>

  <h2>Terms worth checking before you subscribe</h2>
  <ul>
    <li><strong>Cancellation.</strong> Whether you can pause, skip or cancel from the account page without contacting support.</li>
    <li><strong>Delivery interval.</strong> Two weeks versus three changes how much freezer space you need.</li>
    <li><strong>Transition guarantee.</strong> Some brands replace a box a dog refuses to eat; others do not.</li>
    <li><strong>Shipping.</strong> Free or flat-rate, and whether it applies to the first box only.</li>
  </ul>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Which is actually cheaper?</summary><p>For the 72 lb dog quoted here, The Farmer's Dog. That will not hold at every weight or recipe — compare your own dog with the recurring price.</p></details>
    <details><summary>Are the first-box discounts real?</summary><p>Yes, but they are usually 50–60% off and apply once. The second box is the price you will actually pay.</p></details>
    <details><summary>Can I feed a mix of fresh and kibble?</summary><p>Yes, and this is what many owners settle on for cost reasons. Count the calories from both, and use the 14-day transition when introducing any new food.</p></details>
  </div>
 ''',
 [('Costs','Fresh food prices at every weight','3 lb to 100 lb, traced to published rates.','/fresh-dog-food-cost/'),
  ('Switching','The 14-day transition, day by day','25/50/75/100, and the mistake at the end.','/switching-to-fresh-food/'),
  ('By breed','Why Labradors are always hungry','The POMC gene, explained against the study.','/labrador-appetite/')]
)

page(
 'switching-to-fresh-food',
 'Switching to Fresh Food: The 14-Day Transition',
 'A day-by-day 25/50/75/100 schedule for moving a dog off kibble, why overnight changes backfire, and the portion mistake most people make at the end.',
 'Switching',
 'The 14-day switch to fresh food',
 'The schedule is simple. The two things that go wrong are the speed and the portion at the end of it.',
 '6 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>Replace a quarter of the old food on days 1–3, half on days 4–7, three quarters on days 8–11, and all of it from day 12. Then <strong>recalculate the portion</strong> — fresh food carries far fewer calories per gram, so the same bowl size will overfeed.</p>
  </div>

  <h2>The schedule</h2>
  <div class="table-wrap">
    <table>
      <thead><tr><th>Days</th><th>Old food</th><th>New food</th></tr></thead>
      <tbody>
        <tr><td>1–3</td><td class="num">75%</td><td class="num">25%</td></tr>
        <tr><td>4–7</td><td class="num">50%</td><td class="num">50%</td></tr>
        <tr><td>8–11</td><td class="num">25%</td><td class="num">75%</td></tr>
        <tr><td>12–14</td><td class="num">0%</td><td class="num">100%</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">A gradual transition is standard practice when changing a dog's food. A dog with a sensitive stomach or a history of dietary issues may need a slower schedule; ask your vet.</p>

  <h2>Why overnight changes backfire</h2>
  <p>The gut adapts to a diet over days. Replacing the whole bowl at once changes both the ingredient mix and the moisture content in a single meal, which is the combination most likely to produce loose stools. Splitting the change gives the gut time to adjust to each step.</p>

  <div class="note warn">
    <span class="h">The mistake at the end</span>
    <p>On day 12 the bowl looks small. Fresh food is roughly 75% water and carries far fewer calories per gram than kibble, so the same volume delivers a fraction of the energy. People see a half-empty bowl and top it up — and quietly double the calories. Weigh the fresh portion by calories, not by visual volume.</p>
  </div>

  <h2>Practical tips</h2>
  <ul>
    <li>Keep both foods in separate, labelled containers during the transition.</li>
    <li>Freeze fresh food in portioned packs; thaw in the fridge overnight.</li>
    <li>Do not add a probiotic or supplement unless your vet suggests it — it muddies which change caused any reaction.</li>
    <li>If stools loosen at a step, hold at that ratio for two extra days rather than going back to zero.</li>
  </ul>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>How long before I see a difference?</summary><p>Stools usually settle within a week of reaching the new food. Coat and weight changes take weeks to months and are not a reason to rush the transition.</p></details>
    <details><summary>Can I transition faster?</summary><p>Some dogs tolerate a seven-day switch. A cautious 14 days costs little and reduces the chance of having to start over.</p></details>
    <details><summary>What if my dog refuses the new food?</summary><p>Most brands have a guarantee for a refused first box. Check the terms before ordering, and keep the old food available during the transition so the dog is never without something to eat.</p></details>
  </div>
 ''',
 [('Costs','Fresh food prices at every weight','What the same food costs from 3 lb to 100 lb.','/fresh-dog-food-cost/'),
  ("Compare","The Farmer's Dog vs Ollie","Same dog, same fortnight: $151.17 against $170.38.",'/the-farmers-dog-vs-ollie/'),
  ('By breed','Why Golden Retrievers gain weight at two','The 20% energy drop nobody adjusts for.','/golden-retriever-weight/')]
)

print('三页已恢复')
