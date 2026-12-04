# Petzo — how to keep this site running

This is the operating manual. The site is a **pet fact site**: every article is built around one verifiable number from a named source, written as an article (not a calculator, not a feeding chart). Read this before writing anything.

## The one rule

**No number on this site without a source you have opened.** The whole advantage over the AI content farms is traceability. If you cannot point to the paper, breed standard or regulator page, the number does not go on the page. This is not pedantry — it is the only thing that makes these pages worth citing and linking to.

## Daily workflow (1–2 articles)

1. Open `TOPICS.md`. Pick the first `next` row in the current source group.
2. Open `SOURCES.md`. Find the anchor. Open the actual source URL — not a search result, not a blog quoting it.
3. Locate the exact figure. Write down: the number, the sentence it appears in, the DOI or URL. If it differs from what `TOPICS.md` says, **update the topic row** with the real figure.
4. Write the article using `build_articles.py` as the pattern. See "Anatomy of an article" below.
5. Add a source line (`tab-note`) under every table, naming the paper/standard with DOI or link. Existing articles use `Source: Author, Journal, Year (DOI ...)` — match that.
6. Update `sitemap.xml`: add a `<url>` block with today's date as `lastmod`, priority `0.8`.
7. Add internal links: the article's "Where to go next" cards (3 links) plus its entry in the footer "Breeds & feeding" column on **all** pages. Use the batch script in `build_articles.py` as a guide.
8. Run the checks in "Verification" below.
9. Regenerate, screenshot one desktop + one mobile view, and look at them.
10. Commit with a message naming the article: `Add: husky exercise`.

## Anatomy of an article

Keep this structure. It is what makes the page look like a researched article rather than generated filler.

- `<title>` — under 60 characters, states the finding, not a question.
- `meta description` — 140–160 chars, includes the key number.
- `.byline` — "Updated {date} · Researched from published studies · {n} min read".
- `.answer` box — "The short version": 2 paragraphs, the number bolded. Reader gets the answer without scrolling.
- `h2` sections — 4–6. At least one `.table-wrap` with a hard-number table and a `.tab-note` source line.
- At least one `.note` box that complicates the simple story — this is the "correction" that distinguishes the site. Example: the Golden Retriever is not a POMC carrier, despite what other sites say.
- "Questions people ask" — 4 `<details>` FAQ entries. Real questions from search suggestions; answers must not stray beyond the source into veterinary advice.
- "Where to go next" — 3 internal cards.
- `.disclosure` — commission disclosure + "not a veterinary diagnosis".
- Length: 900–1,400 words. Below 900 reads thin; above 1,400 means you are padding.

## Editorial boundaries — do not cross

| Never write | Why |
|---|---|
| A diagnosis, drug dose, or "this treats/prevents X" | YMYL; no veterinary authorisation |
| "We recommend brand X" or a ranked "best of" list | No hands-on testing → review spam signal |
| A price you did not personally check this quarter | Prices change; stale numbers break the whole premise |
| Copy of another site's prose or a news story | Copyright + duplicate content |
| "Data unverified" / "consult a professional" as a substitute for research | Empty disclaimer; can't stand in for a real source |
| A number guessed for the sake of completing a table | This is the exact failure mode the site exists to avoid |

Health topics are framed as **what the research found**, never **what you should do**. When action is unavoidable, write "ask your vet whether..." and stop.

## Adding a source

If an article needs a source not in `SOURCES.md`:

1. Verify the URL returns 200 (or note the 403 to curl and browser-only status).
2. For a paper, confirm the DOI resolves at `https://doi.org/{DOI}` and that Crossref's title matches (`https://api.crossref.org/works/{DOI}`).
3. Add a row to the right tier with today's date, what it supports, and which article uses it.
4. Only then write the article.

## Verification (run every article)

```bash
cd /workspace/petzo
python3 - <<'EOF'
import re, glob
pages = {'/'+f.replace('index.html','') for f in glob.glob('**/index.html', recursive=True)}
bad = []
for f in glob.glob('**/index.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    for h in re.findall(r'href="(/[^"]*)"', s):
        if h == '/style.css': continue
        if h not in pages: bad.append((f, h))
    if 'rel="canonical"' not in s: bad.append((f, 'NO CANONICAL'))
sitemap = open('sitemap.xml', encoding='utf-8').read()
for loc in re.findall(r'<loc>https://petzo\.xyz([^<]+)</loc>', sitemap):
    if loc not in pages: bad.append(('sitemap', loc))
print('pages', len(pages), '| problems:', bad or 'none')
EOF
```

Zero problems required. Then check a rendered page: local server is `python3 -m http.server 8899` from `/workspace/petzo`.

## Site facts

- Static HTML only — no JS, no build step, one CSS file. Deploy by uploading files, not Git builds.
- URLs are extensionless **with a trailing slash**: `/husky-exercise/`. Canonical, sitemap and internal links must all match this exactly.
- Domain in canonical is `petzo.xyz`. If it changes, global-replace before writing new pages.
- robots.txt allows all and points to the sitemap. CF Web Analytics is added by the platform — never hand-write a beacon.

## Publishing cadence

- Aim for 1–2 articles/day, 5–6 days/week. Consistency matters more than bursts.
- Add in batches of ~10 to the sitemap; ping Search Console if available.
- New domains take 90–180 days for first organic clicks. Do not judge the site before month 6.
- Revisit the two self-built assets quarterly: brand price table and breed-standard fact table.

## Stop conditions — check at month 6

Stop and reassess if any of these is true:

- 200 articles published and Search Console total impressions still under 10,000/month.
- 50 pages sampled and more than 30 are not indexed.
- Two consecutive core updates cut traffic by more than half with no recovery.

Otherwise keep going. The discipline — one source, one number, one article — is the product, not the article count.
