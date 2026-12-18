#!/usr/bin/env python3
"""Generate Article/FAQPage/WebSite JSON-LD for every page that lacks it.
Idempotent: pages that already have a script[type=application/ld+json] are skipped.
Run after adding a new article: python3 build_schema.py
"""
import glob
import json
import re
from bs4 import BeautifulSoup

ROOT = '/workspace/petzo'
SITE = 'https://petzo.xyz'
MONTHS = {m: i + 1 for i, m in enumerate([
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
])}


def iso_date(value):
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return value
    m = re.match(r'(\d{1,2})\s+(\w+)\s+(\d{4})', value)
    if m and m.group(2) in MONTHS:
        return f'{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}'
    return None


def main():
    pages = sorted(
        p for p in glob.glob(ROOT + '/**/index.html', recursive=True)
        if 'node_modules' not in p
    )
    sm = open(ROOT + '/sitemap.xml', encoding='utf-8').read()
    changed = 0
    for path in pages:
        rel = path.replace(ROOT + '/', '')
        url = SITE + '/' + rel if rel != 'index.html' else SITE + '/'
        soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
        if soup.find('script', attrs={'type': 'application/ld+json'}):
            continue

        title_tag = soup.title
        title = title_tag.get_text(strip=True) if title_tag else ''
        desc_tag = soup.find('meta', attrs={'name': 'description'})
        desc = desc_tag.get('content', '') if desc_tag else ''
        h1 = soup.find('h1')
        headline = h1.get_text(' ', strip=True) if h1 else title

        dm = re.search(
            r'<loc>' + re.escape(url) + r'</loc>\s*<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>',
            sm
        )
        date = dm.group(1) if dm else None

        figure = soup.find('figure', class_='hero-img')
        img_tag = figure.find('img') if figure else None
        image = ''
        if img_tag and img_tag.get('src', '').startswith('/'):
            image = SITE + img_tag['src']

        faqs = []
        for details in soup.select('.faq details'):
            q = details.find('summary')
            a = details.find('p')
            if q and a:
                faqs.append({
                    '@type': 'Question',
                    'name': q.get_text(' ', strip=True),
                    'acceptedAnswer': {
                        '@type': 'Answer',
                        'text': a.get_text(' ', strip=True)
                    }
                })

        if rel == 'index.html':
            graphs = [{
                '@type': 'WebSite',
                'name': 'Petzo',
                'url': SITE,
                'description': (
                    'Cost and feeding research for pet owners, with every number '
                    'traced to a published source.'
                )
            }]
        else:
            article = {
                '@type': 'Article',
                'headline': headline,
                'description': desc,
                'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
                'author': {'@type': 'Organization', 'name': 'Petzo', 'url': SITE},
                'publisher': {'@type': 'Organization', 'name': 'Petzo', 'url': SITE}
            }
            if date:
                article['dateModified'] = iso_date(date) or date
            if image:
                article['image'] = image
            graphs = [article]
            if faqs:
                graphs.append({'@type': 'FAQPage', 'mainEntity': faqs})

        ld = {'@context': 'https://schema.org', '@graph': graphs}
        script = soup.new_tag('script', type='application/ld+json')
        script.string = json.dumps(ld, ensure_ascii=False, indent=2)
        head = soup.find('head')
        head.append(soup.new_string('\n'))
        head.append(script)
        open(path, 'w', encoding='utf-8').write(str(soup))
        changed += 1

    print(f'pages={len(pages)} schema_added={changed}')


if __name__ == '__main__':
    main()
