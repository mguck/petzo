#!/usr/bin/env python3
"""生成 Petzo 文章页。模板统一，内容各自独立。"""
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
    <div class="col"><b>Feeding</b><a href="/small-dog-feeding/">Small dogs</a><a href="/how-much-to-feed-a-cat/">Cats</a><a href="/golden-retriever-weight/">Golden Retriever</a></div>
  </div>
  <div class="foot-note">Petzo publishes general cost and behaviour information, not veterinary advice. For anything relating to your pet's health, speak to your vet.</div>
</footer>'''

DISC = '<p class="disclosure">Petzo earns a commission if you subscribe through links on this site. Nothing here is a veterinary diagnosis. For questions about your pet\'s health, speak to your vet.</p>'

def page(slug, title, desc, crumbs, h1, dek, read, body, cards):
    cardhtml = '<div class="cards">' + ''.join(
        f'<a class="card" href="{u}"><div class="k">{k}</div><div class="t">{t}</div><div class="d">{d}</div></a>'
        for k, t, d, u in cards) + '</div>'
    html = f'''<!DOCTYPE html>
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
  <div class="byline"><span>Updated 4 December 2026</span><span class="dot">·</span><span>Researched from published studies</span><span class="dot">·</span><span>{read}</span></div>
{body}
  <h2>Where to go next</h2>
{cardhtml}
{DISC}
</main>
{FOOT}
</body>
</html>
'''
    os.makedirs(slug, exist_ok=True)
    open(f'{slug}/index.html', 'w', encoding='utf-8').write(html)
    print('written', slug, len(html), 'bytes')


# ============ 1. 拉布拉多贪吃基因 ============
page(
 'labrador-appetite',
 'Why Labradors Are Always Hungry: The POMC Gene, Explained',
 'A 2016 Cambridge study found a POMC deletion in about 12% of Labradors that changes fullness signalling. It is not willpower — and Golden Retrievers do not carry it.',
 'Dogs<span>/</span>Labrador',
 'Why Labradors are always hungry',
 'The most studied appetite gene in dogs turns out to be real, common in Labs, and completely absent from the breed people usually lump in with them.',
 '7 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>About <strong>12% of Labradors</strong> carry a 14-base deletion in the POMC gene that disrupts two peptides involved in feeling full. Carriers weigh more, are more food-motivated, and are more common among assistance dogs than pets. This is a documented genetic difference, not a training failure.</p>
    <p>Just as useful: the same study checked other breeds and found the deletion <strong>only in Labradors and their close relative the flat-coated retriever</strong>. Golden Retrievers were not carriers.</p>
  </div>

  <h2>What the study actually found</h2>
  <p>In 2016, a Cambridge-led team published in <em>Cell Metabolism</em> the first obesity-associated gene variant in dogs. Sequencing candidate genes in Labradors turned up a 14-base deletion in pro-opiomelanocortin, a gene that produces several signalling peptides including &beta;-MSH and &beta;-endorphin.</p>
  <p>The deletion interrupts those two peptides. Both are involved in energy balance, and both are implicated in the feeling of fullness. In practice, dogs carrying it are hungrier and heavier.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Finding</th><th>Figure</th></tr></thead>
      <tbody>
        <tr><td>Allele frequency in Labradors</td><td class="num">~12%</td></tr>
        <tr><td>Body weight effect per allele</td><td class="num">0.33 SD</td></tr>
        <tr><td>Average weight difference reported</td><td class="num">~2 kg</td></tr>
        <tr><td>Carriers among assistance dogs</td><td class="num">Higher than pets</td></tr>
        <tr><td>Other breeds carrying it</td><td>Flat-coated retriever only</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Source: Raffan et al., <em>Cell Metabolism</em>, 2016 (DOI <a href="https://doi.org/10.1016/j.cmet.2016.04.012" rel="nofollow">10.1016/j.cmet.2016.04.012</a>). The paper examined 310 pet and assistance Labradors plus a discovery set. Effect sizes are population averages; individual dogs vary widely.</p>

  <p>One detail explains why the mutation persists: it is <strong>more common in Labradors bred as assistance dogs</strong> than in pets. A dog that is intensely food-motivated is easier to train with food rewards. The same trait that makes a Labrador a good assistance dog makes a pet Labrador harder to keep lean.</p>

  <div class="note">
    <span class="h">This is not about willpower — but it is not a free pass either</span>
    <p>The gene affects how full a dog feels, not what goes in the bowl. A carrier genuinely experiences more hunger. But the extra weight is still the result of calories eaten, which means the useful response is environmental: measured portions, no free-feeding, and food used deliberately rather than on demand.</p>
  </div>

  <h2>The Golden Retriever correction</h2>
  <p>Search "retriever greed gene" and you will find the study summarised as applying to Labradors <em>and Golden Retrievers</em>. It does not. The team looked across breeds and found the deletion in Labradors and flat-coated retrievers, and nowhere else tested.</p>
  <p>This distinction matters because it changes the explanation. A Golden that never stops eating displays ordinary retriever food motivation, which is real but not the same documented mutation. Treating the two breeds as genetically identical produces the wrong expectation — and, for Golden owners, an excuse that does not hold.</p>

  <h2>What to do with this information</h2>
  <p>There is no commercial test you need in order to act. The practical steps are the same whether a dog carries the deletion or simply loves food, which covers most Labradors:</p>
  <ul>
    <li><strong>Weigh the ration.</strong> A carrier should not have access to a full bowl. Measuring removes the part of overfeeding that comes from the scoop rather than the dog.</li>
    <li><strong>Make food last longer.</strong> Puzzle feeders and slow bowls increase the time spent eating without adding calories, which matters for a dog whose fullness signal is weaker.</li>
    <li><strong>Count the treats.</strong> Training a highly food-motivated dog uses a lot of rewards. Those calories belong in the daily total.</li>
    <li><strong>Judge by body condition, not appetite.</strong> A Lab that begs constantly at an ideal body condition is behaving normally. The ribs and waist decide, not the complaining.</li>
  </ul>
  <p>The uncomfortable implication is that "he's a Lab, they're always hungry" works as both an observation and an excuse. The gene explains the hunger. It does not explain the weight — that part is still a decision about how much food is put down.</p>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Can I test my dog for the POMC deletion?</summary><p>Research and veterinary genetics labs offer tests, but for a pet the result rarely changes anything. The management — measured portions, controlled treats, body-condition checks — is identical whether the dog carries it or not. It is more useful for breeders making selection decisions.</p></details>
    <details><summary>Does this mean my Lab is doomed to be overweight?</summary><p>No. Carriers average heavier as a population, but the effect is modest — roughly a third of a standard deviation in body weight per copy of the gene. Plenty of carriers stay lean, and plenty of non-carriers do not. Management still decides the outcome for an individual dog.</p></details>
    <details><summary>Why are assistance dogs more likely to carry it?</summary><p>Because food-motivated dogs are easier to train with food rewards, so the trait has been indirectly selected for in those lines. The study found the deletion at higher frequency in assistance-dog Labradors than in pets.</p></details>
    <details><summary>Are other food-motivated breeds carrying a different gene?</summary><p>Other genetic influences on appetite and weight exist and are being studied, but this specific, well-replicated deletion is so far confined to Labradors and flat-coated retrievers. It should not be generalised to all breeds.</p></details>
  </div>
 ''',
 [('Costs','What fresh food costs at every weight','3 lb to 100 lb, traced to published rates.' ,'/fresh-dog-food-cost/'),
  ('By breed','Why Golden Retrievers gain weight at two','The 20% drop in energy needs that nobody adjusts for.','/golden-retriever-weight/'),
  ('By breed','The small dog food paradox','Twice the calories per kilogram, and a price floor under 10 lb.','/small-dog-feeding/')]
)


# ============ 2. 法斗散热 ============
page(
 'french-bulldog-heat',
 'Why French Bulldogs Overheat: The 14x Figure, Explained',
 'A UK study of 900,000 dogs found bulldogs 14 times more likely to die of heatstroke than Labradors. The reason is anatomy, not bad ownership.',
 'Dogs<span>/</span>French Bulldog',
 'Why French Bulldogs overheat',
 'It is not that flat-faced dogs feel the heat more. It is that the mechanism dogs use to cool down physically does not work as well in a short nose.',
 '6 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>A study of roughly <strong>900,000 UK dogs</strong> found bulldogs were about <strong>14 times more likely</strong> to suffer heatstroke than Labrador retrievers. French bulldogs, pugs and chow-chows were also high risk. The cause is structural: a shortened upper airway raises resistance and reduces the surface available for evaporative cooling.</p>
    <p>The practical consequence is that the temperature at which a walk becomes risky is <strong>lower for a flat-faced dog than for a long-nosed one</strong> — often well below what a human would call hot.</p>
  </div>

  <h2>Why panting fails in a short nose</h2>
  <p>Dogs do not sweat through their skin. They cool primarily by panting: moving air across the moist surfaces of the nose and upper airway so that heat is lost as water evaporates. A flattened skull compresses the soft tissue of that airway without shrinking it in proportion. The result is narrower passages, more resistance, and less evaporative surface.</p>
  <p>Researchers put it bluntly: brachycephalic dogs may generate more heat simply by gasping to breathe than they lose by panting. Exercise and excitement both increase the demand at exactly the moment the system is least able to meet it.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Evidence</th><th>Finding</th></tr></thead>
      <tbody>
        <tr><td>UK medical records, ~900,000 dogs</td><td>Bulldogs ~14× heatstroke risk vs Labradors</td></tr>
        <tr><td>Extreme brachycephalic breeds</td><td>~15× more likely to have a breed-related insurance claim</td></tr>
        <tr><td>Parked-car temperatures, UK, 2 years</td><td>Exceeded 25°C in every month of the year</td></tr>
        <tr><td>Hottest interval in parked cars</td><td>4–5pm, not midday</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Sources: Hall, Carter &amp; O'Neill 2020, <em>Scientific Reports</em> (<a href="https://doi.org/10.1038/s41598-020-66015-8" rel="nofollow">doi:10.1038/s41598-020-66015-8</a>) — 900,000 UK dogs; Nottingham Trent parked-car study published in <em>Open Veterinary Journal</em>, which recorded in-car temperatures daily for two years. The 25°C threshold is cited as a level at which overheating can occur in brachycephalic breeds; above 35°C it is dangerous for all breeds.</p>

  <div class="note warn">
    <span class="h">The 4–5pm detail is the one people miss</span>
    <p>The parked-car study found the highest proportion of dangerous readings in late afternoon, not at noon. Most public warnings start in May and focus on midday. If you are out with a flat-faced dog in warm weather, the late-afternoon walk is often the riskier one, even when the air feels cooler than it did at lunchtime.</p>
  </div>

  <h2>Body condition changes the answer more than breed</h2>
  <p>Here is the part that cuts against the simple "flat faces overheat" story. A 2017 study compared 52 brachycephalic and 53 non-brachycephalic dogs under cool and hot conditions. Flat-faced dogs did have less capacity to regulate heat. But <strong>body condition score predicted body temperature better than breed type did</strong>, regardless of environment.</p>
  <p>In other words, an overweight long-nosed dog can be in more trouble than a lean flat-nosed one. Airway shape sets the ceiling; body fat lowers it further. The two risks stack, and the one you can change quickly is the weight.</p>
  <p>The same UK record study found that dogs above average weight for their breed had about one and a half times the heatstroke risk of smaller dogs, and dogs over two years old were also over-represented.</p>

  <h2>What this means for a daily walk</h2>
  <p>There is no single temperature at which a walk becomes unsafe for every dog — humidity, coat, fitness and exercise intensity all shift the line. But three rules follow directly from the evidence:</p>
  <ul>
    <li><strong>Read the air, not the forecast.</strong> A warm, still, humid afternoon is worse for a flat-faced dog than a dry one at the same number.</li>
    <li><strong>Keep the intensity low.</strong> The risk scales with exertion. Slow walking on a lead, with frequent stops, is a different activity from off-lead running.</li>
    <li><strong>Never leave the dog in the car.</strong> The car study recorded dangerous temperatures in every month, including winter, and the hottest part of the day was late afternoon.</li>
  </ul>
  <p>Early signs of heatstroke include heavy panting, red or dark gums and tongue, confusion and unsteadiness. This is a veterinary emergency — cooling and professional treatment are time-critical.</p>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Is 25°C really dangerous for a French bulldog?</summary><p>25°C is cited by researchers as a temperature at which brachycephalic dogs can overheat, not a guaranteed danger point for every dog. Humidity, exertion and the individual dog's airway all matter. Treat it as a signal to reduce intensity and watch closely, not as a precise cutoff.</p></details>
    <details><summary>Does keeping my Frenchie lean actually help?</summary><p>Yes. The 2017 comparative study found body condition was a stronger predictor of body temperature than breed type. Weight is the risk factor you can act on most directly.</p></details>
    <details><summary>Are cooling mats worth it for flat-faced dogs?</summary><p>They can help a dog settle in a hot room, but they do not fix the airway problem and they are not a substitute for avoiding heat and exertion. A mat is a useful extra, not the plan.</p></details>
    <details><summary>Do all flat-faced breeds carry the same risk?</summary><p>No. The risk tracks how extreme the conformation is. French and English bulldogs and pugs are consistently among the highest-risk breeds; moderately flat-faced dogs are less affected. Body condition modifies the risk for all of them.</p></details>
  </div>
 ''',
 [('By breed','Why Labradors are always hungry','The POMC gene, 12% of Labs, and why Goldens are different.','/labrador-appetite/'),
  ('By breed','The small dog food paradox','Small dogs need more calories per kilogram, not fewer.','/small-dog-feeding/'),
  ('Costs','Fresh food costs at every weight','What the same food costs from 3 lb to 100 lb.','/fresh-dog-food-cost/')]
)


# ============ 3. 腊肠犬跳跃 ============
page(
 'dachshund-jumping',
 'Should Dachshunds Be Allowed to Jump? The Evidence Is Backwards',
 'The common advice to ban jumping is not supported by the best study on dachshunds. The real risk factors are back length and body weight.',
 'Dogs<span>/</span>Dachshund',
 'Should Dachshunds be allowed to jump?',
 'Almost every dachshund owner is told to stop the sofa jumping. The largest lifestyle study of the breed found the opposite association — and explained why.',
 '7 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>In a survey of <strong>2,031 dachshunds</strong>, dogs that were <strong>allowed</strong> to jump on and off furniture had <em>lower</em> odds of intervertebral disc disease (IVDD) than dogs that were not. Dogs exercised more than an hour a day also had lower odds.</p>
    <p>This does not prove jumping protects the spine. It is almost certainly <strong>reverse causation</strong>: owners ban jumping after their dog shows signs of back trouble. What the study does show is that the standard advice rests on weak ground — and that the factors with real evidence behind them are body weight and back length.</p>
  </div>

  <h2>The study everyone quotes in reverse</h2>
  <p>DachsLife 2015, run with the Royal Veterinary College, gathered lifestyle data on 2,031 dachshunds. Just under 16% had been diagnosed with IVDD. The researchers looked at which factors were associated with a diagnosis.</p>
  <p>Among the findings: dogs described as moderately or highly active had lower odds of IVDD; dogs exercised under 30 minutes a day had higher odds; and dogs not allowed to jump on furniture had higher odds. No causal claim was made — the authors were explicit that a survey cannot establish direction.</p>

  <div class="note warn">
    <span class="h">Why the jumping result is probably backwards</span>
    <p>The most likely explanation is that owners restrict jumping <em>because</em> their dog has already shown back pain or stiffness. The restriction follows the disease, not the other way round. The same pattern appears with joint supplements: dogs given glucosamine were more likely to have IVDD, plainly because owners started supplements after a diagnosis. Reading either finding as cause and effect gets it exactly wrong.</p>
  </div>

  <h2>What actually predicts disc disease</h2>
  <p>A separate 2013 study from the Royal Veterinary College measured 700 dogs and quantified the relationship between body shape and disc extrusion. The key measure was the ratio of back length to height at the withers — how long and low the dog is.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Back length : height ratio</th><th>Probability of disc extrusion</th></tr></thead>
      <tbody>
        <tr><td>1.1</td><td class="num">0.30</td></tr>
        <tr><td>1.5</td><td class="num">0.68</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Source: Packer et al., <em>PLOS ONE</em>, 2013, "How long and low can you go?" (<a href="https://doi.org/10.1371/journal.pone.0069650" rel="nofollow">doi:10.1371/journal.pone.0069650</a>). Figures are modelled probabilities for miniature dachshunds at a fixed age and body condition score. The study also found that being overweight and having a smaller skeleton significantly increased risk.</p>

  <p>The same study found that excess body weight raised the risk independently of shape, and other work has linked above-average body weight across breeds to roughly 2.3 times the odds of an osteoarthritis diagnosis. Of all the things an owner can influence, keeping the dog lean has the strongest support.</p>

  <h2>The practical answer</h2>
  <p>This is not a licence to let a dachshund launch itself off a high bed every night. Sudden impacts can injure a spine, and a dog that has already been diagnosed with disc disease is a different case — those dogs are usually managed with restricted jumping and stairs on veterinary advice.</p>
  <p>For a healthy, lean, well-muscled dachshund, the sensible position is:</p>
  <ul>
    <li><strong>Do not blame normal activity.</strong> Everyday movement is not the main driver of disc disease, and very low exercise was associated with worse outcomes in the survey.</li>
    <li><strong>Manage the extreme drops.</strong> A ramp or steps beside a high bed reduces the one-off hard landing without turning the dog into a invalid.</li>
    <li><strong>Keep the weight down.</strong> This is the risk factor with the clearest evidence and the one entirely under your control.</li>
    <li><strong>Use a harness rather than a neck collar</strong> for long-backed breeds, to avoid putting pressure on the neck and spine.</li>
  </ul>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>So is jumping safe for dachshunds or not?</summary><p>For a healthy dog at a good body weight, the survey evidence does not support banning ordinary jumping — and suggests active dogs do better. But a hard fall onto a slippery floor can injure any dog, and a dog with a diagnosis needs veterinary guidance. The honest answer is "normal activity is fine, extreme impacts are worth managing".</p></details>
    <details><summary>What is IVDD, in plain terms?</summary><p>Intervertebral disc disease is when a disc in the spine degenerates and presses on the spinal cord. In dachshunds the discs degenerate early, which is why the breed is over-represented. It ranges from pain to paralysis and is a veterinary matter, not something this page can assess.</p></details>
    <details><summary>Does a longer-backed dachshund have more risk?</summary><p>Yes — the 2013 study found risk rose with the back-length-to-height ratio, from roughly 0.30 at a ratio of 1.1 to 0.68 at 1.5. This is why breed standards that reward exaggerated length and very short legs are a welfare concern.</p></details>
    <details><summary>Should I give my dachshund joint supplements?</summary><p>Ask your vet. The survey found an association between supplement use and IVDD, but that is almost certainly because owners started supplements after a problem appeared. It is not evidence that supplements cause harm.</p></details>
  </div>
 ''',
 [('By breed','Why Labradors are always hungry','The POMC gene and what it does — and does not — explain.','/labrador-appetite/'),
  ('Costs','What fresh food costs at every weight','3 lb to 100 lb, traced to published rates.','/fresh-dog-food-cost/'),
  ('Feeding','The small dog paradox','Why small dogs need more calories per kilogram.','/small-dog-feeding/')]
)


# ============ 4. 边牧精神需求 ============
page(
 'border-collie-exercise',
 'A Border Collie Does Not Need a Longer Walk — It Needs a Job',
 'AKC, working-line history and the reason two hours of running can still leave a Border Collie unsettled. Mental work is not an optional extra for this breed.',
 'Dogs<span>/</span>Border Collie',
 'A Border Collie does not need a longer walk',
 'Owners keep adding miles to the lead walk and wonder why the dog is still restless. The breed was selected to make decisions alone, all day. Running in a straight line is not the same thing.',
 '6 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>Border Collies were bred to work livestock over large areas, making independent decisions for hours. The AKC describes them as needing <strong>mental stimulation as well as physical exercise</strong>, and warns they are a poor fit for households without time for both.</p>
    <p>This is why "how many miles a day" is the wrong question. A tired body and an under-used brain produce the same restless, destructive dog that people then try to fix with even more running.</p>
  </div>

  <h2>The breed is a working dog, not an energetic pet</h2>
  <p>The Border Collie's defining trait is not stamina. It is the "herding eye" — an intense, controlled focus used to move livestock. Old Hemp, born in 1893 and considered the founder of the modern breed, reportedly worked sheep with very little training because the instinct was already there.</p>
  <p>A dog selected for centuries to solve problems independently does not switch that off in a suburban living room. Without an outlet, the behaviour goes somewhere the owner does not want: herding children, obsessing over shadows, or destroying the house.</p>
  <p>The <a href="https://www.akc.org/dog-breeds/border-collie/" rel="nofollow">AKC breed page</a>'s own guidance is unusually direct: Border Collies "always need to have something to do", and without enough activity and mental stimulation they can become "neurotic, obsessive and destructive". Rescue organisations report placing thousands of unwanted Border Collies — dogs given up because their owners could not meet a need that was entirely predictable.</p>

  <div class="note">
    <span class="h">Mental work is not a treat you add after the walk</span>
    <p>For this breed, ten minutes of training that requires decisions can be more settling than another mile of mindless lead walking. The walk provides physical fatigue; the job provides the thing the dog was actually bred to do. They are not interchangeable.</p>
  </div>

  <h2>What counts as a job</h2>
  <p>A job is anything that asks the dog to figure something out, not just to move. In practice:</p>
  <ul>
    <li><strong>Scent work.</strong> Nose games use a large part of the brain and tire a dog quickly without the joint impact of running.</li>
    <li><strong>Training with real difficulty.</strong> Teaching new behaviours, not repeating the ten the dog already knows. The learning is the point.</li>
    <li><strong>Dog sports.</strong> Agility, herding, obedience and flyball are structural outlets for the drive.</li>
    <li><strong>Fetch with a rule.</strong> Even a simple "name that toy" game turns a physical activity into a decision-making one.</li>
  </ul>
  <p>Notice what these have in common: the dog has to pay attention and choose. A treadmill or a long lead walk around the same block provides neither.</p>

  <h2>Where the "smartest dog" label comes from</h2>
  <p>The Border Collie's reputation for intelligence largely traces to Stanley Coren's 1994 book <em>The Intelligence of Dogs</em>, which ranked 110 breeds using assessments from 200 obedience judges and put the Border Collie first. That ranking is based on trainability and obedience, not a general measure of intelligence — a distinction often lost in repetition.</p>
  <p>The practical point survives the simplification: this is a dog that learns fast, including the things you do not intend to teach. It learns that whining gets attention. It learns that the bin can be opened. An intelligent dog with nothing to do will write its own curriculum.</p>

  <h2>Who should not get one</h2>
  <p>This is the part breed pages usually bury. A Border Collie is a poor choice for a first-time owner, for a household where everyone is out all day, or for anyone whose idea of exercise is a weekend hike. The breed needs daily engagement, not occasional bursts, and the need lasts its whole 12–15 year life.</p>
  <p>People often choose the breed because it is beautiful and clever. Those are precisely the qualities that create the problem when the temperament has nowhere to go.</p>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>How much exercise does a Border Collie need?</summary><p>The AKC does not give a single number and warns that both physical and mental exercise are required. Most working-bred dogs need substantial daily activity plus dedicated brain work. A number alone will mislead you — the mental half is the part that is usually missing.</p></details>
    <details><summary>Can a Border Collie live in an apartment?</summary><p>Yes, if the mental and physical needs are genuinely met elsewhere. Square footage is not the deciding factor; access to training, scent work and varied exercise is. An apartment dog with a job is better off than a house dog with a garden and nothing to do.</p></details>
    <details><summary>Will more running calm my Border Collie down?</summary><p>Often not, and it can build a dog that runs ever further without settling. The restlessness is usually unmet drive rather than unused energy. Add decision-making work before adding miles.</p></details>
    <details><summary>Are Border Collies good with children?</summary><p>The AKC notes the herding instinct can lead them to herd children during play, and recommends homes with older children who understand appropriate interaction. As with any breed, supervision is required.</p></details>
  </div>
 ''',
 [('By breed','Why Golden Retrievers gain weight at two','Energy needs fall 20% while the bowl stays full.','/golden-retriever-weight/'),
  ('By breed','Why Labradors are always hungry','The POMC gene, explained against the actual study.','/labrador-appetite/'),
  ('Costs','Fresh food costs at every weight','What the same food costs from 3 lb to 100 lb.','/fresh-dog-food-cost/')]
)

# ============ 5. 缅因猫体型 ============
page(
 'maine-coon-size',
 'When Is a Maine Coon Fully Grown? The Four-Year Answer',
 'TICA puts full maturity at four years. A one-year-old Maine Coon is only 60–70% of its adult size — which is why so many are overfed or misjudged.',
 'Cats<span>/</span>Maine Coon',
 'When is a Maine Coon fully grown?',
 'A Maine Coon at twelve months is not a small adult. It is a large kitten, about two-thirds of the way there. The standard says four years.',
 '6 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>TICA states that Maine Coons do not typically reach full maturity until <strong>four years of age</strong>. At twelve months most are only <strong>60–70% of adult size</strong>; around two years, roughly 80–85%.</p>
    <p>That single fact explains two common mistakes: assuming a year-old cat is "too small" and pushing food, and assuming a two-year-old is finished and feeding it as a fully grown adult while it is still building muscle and bone.</p>
  </div>

  <h2>The numbers from the breed standards</h2>
  <p>Registries differ slightly, which is itself worth knowing before you compare your cat to a photo online.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Source</th><th>Adult male</th><th>Adult female</th><th>Maturity</th></tr></thead>
      <tbody>
        <tr><td>TICA</td><td class="num">18–22 lb</td><td class="num">12–15 lb</td><td class="num">~4 years</td></tr>
        <tr><td>CFA</td><td class="num">15–25 lb</td><td class="num">8–14 lb</td><td class="num">3–5 years</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Sources: <a href="https://tica.org/breeds/" rel="nofollow">TICA breed page</a> and <a href="https://cfa.org/breeds/" rel="nofollow">CFA breed data</a>, growth data as published by breed organisations. Ranges are healthy breed-typical animals, not targets and not limits. Individual cats, especially from different bloodlines, sit outside them.</p>

  <h2>The growth curve in practice</h2>
  <p>Breeders describe a lengthy "awkward teenager" phase between roughly six and eighteen months: long legs, oversized ears, patchy coat and a head that looks too small for the body. A Maine Coon that looks gangly at eight months is developing normally.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Age</th><th>Typical male</th><th>Approx. adult size</th></tr></thead>
      <tbody>
        <tr><td>1 year</td><td class="num">13–18 lb</td><td class="num">60–70%</td></tr>
        <tr><td>2 years</td><td class="num">16–22 lb</td><td class="num">80–85%</td></tr>
        <tr><td>3 years</td><td class="num">17–24 lb</td><td class="num">Near full</td></tr>
        <tr><td>4–5 years</td><td class="num">18–25 lb</td><td class="num">Fully mature</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Weights are reported ranges from breeders and owner communities, not registry requirements. Females run consistently lighter. Use body condition, not a target weight, to judge an individual cat.</p>

  <h2>The mistake this creates</h2>
  <p>Owners compare their one-year-old to an adult Maine Coon online, decide it is underdeveloped, and increase the food. The cat is not underdeveloped — it is on a four-year curve. Extra calories at this stage do not make a bigger skeleton; they make a heavier cat.</p>
  <p>The reverse mistake happens at two years. The cat looks substantial and the owner treats it as finished, but the chest, muscle and ruff are still developing through year three and four. This matters less for calories than for how you read weight changes: a slow rise through the third year can be growth rather than fat, while the same rise in a one-year-old on excess food is more likely to be the latter.</p>

  <div class="note">
    <span class="h">Bigger is not the same as healthier</span>
    <p>Record-breaking cats are outliers, not a breed goal. The breed standard explicitly penalises flabbiness and obesity and requires excellent muscular condition. A cat at the lower end of the range with good muscle and a visible waist is in better shape than a heavier one without.</p>
  </div>

  <h2>Weighing a cat that is still growing</h2>
  <p>Monthly weighing is useful for a Maine Coon longer than for most breeds, because the growth window is so long. The practical method is to weigh the carrier with the cat in it, then subtract the carrier's weight — far less stressful than trying to get a large cat to stand still on a scale.</p>
  <p>A cat that loses weight, or stays flat for two consecutive months during the growth phase, warrants a vet call. A cat that gains steadily through year two is doing what the breed does.</p>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Is my two-year-old Maine Coon done growing?</summary><p>Not quite. Most are around 80–85% of adult size at two and continue filling out in chest and muscle through year three, with full type arriving around four. Height and length mostly settle earlier; mass takes longer.</p></details>
    <details><summary>Why does my Maine Coon look so thin at one year?</summary><p>The "awkward teenager" phase is normal for the breed — long legs, a narrow frame and a coat that has not filled in yet. Compare body condition rather than silhouette: ribs easy to feel under a thin layer, and a waist visible from above.</p></details>
    <details><summary>Do Maine Coons really weigh 25 pounds?</summary><p>Some do, particularly large-bodied neutered males, and CFA-derived ranges run to 25 lb. But TICA puts typical adult males at 18–22 lb. A 25 lb cat is at the extreme of the range, not the expectation.</p></details>
    <details><summary>Should I feed a Maine Coon kitten differently?</summary><p>It needs a diet appropriate for growth, but the main risk is pushing food to reach an online number. Growth to four years is slow and steady; overfeeding to accelerate it only adds fat. Ask your vet about body condition at each stage.</p></details>
  </div>
 ''',
 [('Cats','How much should I feed my cat?','Why dry and wet food cannot be compared by weight.','/how-much-to-feed-a-cat/'),
  ('Costs','Fresh food costs at every weight','What the same food costs from 3 lb to 100 lb.','/fresh-dog-food-cost/'),
  ('By breed','Why Labradors are always hungry','The POMC gene, explained against the actual study.','/labrador-appetite/')]
)

# ============ 6. 狗粮袋为什么过量 ============
page(
 'why-food-bag-overfeeds',
 'Why the Feeding Chart on the Dog Food Bag Is Always Too Much',
 'AAFCO calls feeding directions guidelines that may need revising. The chart is written for a hypothetical average dog, in cups, across a wide weight range — four reasons it overshoots.',
 'Dogs<span>/</span>Feeding',
 'Why the number on the dog food bag is too high',
 'The feeding chart is a regulatory starting point, not a portion calculated for your dog. Four built-in reasons it tends to overshoot — and what to use instead.',
 '6 min read',
 '''
  <div class="answer">
    <div class="label">The short version</div>
    <p>AAFCO, the body whose model rules govern US pet food labels, says feeding directions are <strong>"guidelines that may need revising based on a particular animal's activities and condition"</strong>. The chart is legally required, but it is not personalised.</p>
    <p>It is written in cups across broad weight bands, for a hypothetical dog of average activity. That combination systematically overstates the amount for a neutered, moderately active house dog — which is most dogs.</p>
  </div>

  <h2>What the label is actually for</h2>
  <p>Under AAFCO's model rules, a complete-and-balanced food must carry feeding directions specifying at least how much to give per unit of body weight per day. The point is to tell you how to feed the food so that the "complete and balanced" claim holds. It is a labelling requirement, not a nutritional service.</p>
  <p>AAFCO's own consumer guidance is explicit: feeding directions are guidelines that may need revising for the individual animal, and if a pet is gaining or losing weight, intake should be adjusted. In other words, the regulator already tells you the number on the bag is a starting point.</p>

  <div class="note">
    <span class="h">The adequacy statement is the part worth reading</span>
    <p>Separate from the feeding chart is the nutritional adequacy statement, usually in small print. It says whether the food is complete and balanced for a life stage, and whether that was established by a feeding trial or by formulation. Two foods can both carry the claim via very different evidence. AAFCO directs owners to this statement first; the portion chart comes second.</p>
  </div>

  <h2>Four reasons the number runs high</h2>

  <h3>1. It covers a weight band, not your dog</h3>
  <p>A typical chart says "30–50 lb: 2 cups". That single amount has to work for a 30 lb dog and a 50 lb dog whose energy needs differ by roughly 40%. Label writers cannot print a row for every weight, so they choose a figure that covers the band without underfeeding the dog at the top of it.</p>

  <h3>2. It assumes average activity</h3>
  <p>The hypothetical dog behind the chart is moderately active. A neutered adult pet that sleeps most of the day needs materially less. A working or sporting dog needs more. The chart has no way to know which one is sitting in your kitchen.</p>

  <h3>3. It is expressed in cups</h3>
  <p>Cups measure volume, not energy, and kibble density varies enormously between formulas. One cup might carry 300 kcal and another 450. A cup of one food can equal a cup and a half of another. The chart's number is only valid for the exact food in that exact bag — and it quietly assumes you are using a standard measuring cup, not a mug.</p>

  <h3>4. Scooping error compounds</h3>
  <p>A heaped scoop versus a level one is an easy 10–15% difference. Repeated daily, that small error is enough to move a dog's weight over a season. This is why a kitchen scale changes feeding accuracy more than any chart ever will.</p>

  <h2>What to use instead</h2>
  <p>The method veterinary nutritionists use starts from calories rather than cups. Resting energy requirement is <strong>70 × (body weight in kg)<sup>0.75</sup></strong>. Multiply by a lifestyle factor — 1.6 for a neutered adult, 1.8 for an intact adult, 2.0 or more for a working dog — then divide by the food's own calorie density, printed on the bag as kcal per cup or per kilogram.</p>

  <div class="table-wrap">
    <table>
      <thead><tr><th>Dog</th><th>RER</th><th>Factor</th><th>Daily calories</th><th>Dry food (3,600 kcal/kg)</th></tr></thead>
      <tbody>
        <tr><td>20 lb, neutered adult</td><td class="num">407 kcal</td><td class="num">1.6</td><td class="num">651 kcal</td><td class="num">181 g</td></tr>
        <tr><td>45 lb, neutered adult</td><td class="num">750 kcal</td><td class="num">1.6</td><td class="num">1,200 kcal</td><td class="num">333 g</td></tr>
        <tr><td>65 lb, neutered adult</td><td class="num">886 kcal</td><td class="num">1.6</td><td class="num">1,417 kcal</td><td class="num">394 g</td></tr>
        <tr><td>20 lb, working dog</td><td class="num">407 kcal</td><td class="num">2.0</td><td class="num">814 kcal</td><td class="num">226 g</td></tr>
      </tbody>
    </table>
  </div>
  <p class="tab-note">Calculated from RER = 70 × kg^0.75 with standard maintenance factors. Real individual needs vary by at least 20%, so these are starting estimates. Convert to your food using its own kcal/kg figure — the number above assumes 3,600 kcal/kg, and many foods sit between 3,200 and 4,200.</p>

  <p>Then do the thing the bag cannot do: check the dog. Ribs easy to feel under a thin layer, a waist visible from above, and a tuck from the side mean the amount is right. If they are hard to feel, cut by about 10% and recheck in three weeks. The formula gets you close; body condition closes the gap.</p>

  <div class="note warn">
    <span class="h">Count the treats</span>
    <p>The widely used guideline is that treats should stay under 10% of daily calories. A 45 lb dog on 1,200 kcal has a treat budget around 120 kcal — a couple of training biscuits, not a chew plus table scraps plus the biscuit. This is the most common reason a correct portion still produces weight gain.</p>
  </div>

  <h2>Questions people ask</h2>
  <div class="faq">
    <details><summary>Is the feeding chart wrong, or just conservative?</summary><p>Conservative by design. It has to cover a weight band and an unstated activity level without underfeeding anyone at the top end. AAFCO itself calls the directions guidelines that may need revising for the individual animal. Read them as a first estimate.</p></details>
    <details><summary>Why does my dog gain weight on the recommended amount?</summary><p>Most often because the amount was set for a more active dog, treats are not counted, or the scoop is larger than the chart assumes. Check body condition, then reduce the measured ration by about 10% and recheck in three weeks.</p></details>
    <details><summary>Are cups or grams more reliable?</summary><p>Grams. Kibble density varies between 3,200 and 4,200 kcal/kg, so a cup is not a fixed quantity of energy. A kitchen scale also removes the level-versus-heaped scoop error.</p></details>
    <details><summary>What is the nutritional adequacy statement?</summary><p>The small-print line saying the food is complete and balanced for a life stage, and whether that was shown by an AAFCO feeding trial or by nutrient formulation. AAFCO directs owners to read this statement when selecting a food; it says more about the food than the portion chart does.</p></details>
  </div>
 ''',
 [('By breed','Why Golden Retrievers gain weight at two','The 20% drop in energy needs that nobody adjusts for.','/golden-retriever-weight/'),
  ('By breed','Why Labradors are always hungry','What the POMC study actually found in 12% of Labs.','/labrador-appetite/'),
  ('Costs','Fresh food costs at every weight','What the same food costs from 3 lb to 100 lb.','/fresh-dog-food-cost/')]
)

print('第一批 6 篇完成')
