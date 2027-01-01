#!/usr/bin/env python3
"""Cherche, pour chaque source du catalogue, une adresse de flux qui répond. Écrit feeds.json."""
import concurrent.futures as cf
import datetime, json, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

AGENT = {'User-Agent': 'Mozilla/5.0 (compatible; BeaRSS feed check)'}


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=15) as r:
        return r.read(3_000_000), r.geturl()


def is_feed(url):
    try:
        body, final = fetch(url)
        root = ET.fromstring(body.strip())
        tag = root.tag.split('}')[-1].lower()
        items = [e for e in root.iter() if e.tag.split('}')[-1] in ('item', 'entry')]
        return final if tag in ('rss', 'feed', 'rdf') and items else None
    except Exception:
        return None


def discover(site):
    candidates = []
    try:
        body, final = fetch(site)
        for tag in re.findall(r'<link\b[^>]*>', body.decode('utf-8', 'replace'), re.I):
            if re.search(r'(rss|atom)\+xml', tag, re.I) and not re.search('comment', tag, re.I):
                href = re.search(r'href\s*=\s*["\']([^"\']+)', tag, re.I)
                if href:
                    candidates.append(urllib.parse.urljoin(final, href.group(1).replace('&amp;', '&')))
        if urllib.parse.urlparse(site).path in ('', '/'):
            candidates += [urllib.parse.urljoin(final, p) for p in ('/feed', '/rss.xml', '/rss', '/feed.xml')]
    except Exception:
        pass
    for url in candidates[:6]:
        found = is_feed(url)
        if found:
            return found
    return None


def check(entry):
    key, (site, known) = entry
    return key, (known and is_feed(known)) or discover(site)


def catalogue(html):
    sources = {}
    for line in html.splitlines():
        if line.strip().startswith('pub('):
            urls = re.findall(r'["\'](https?://[^"\']+)["\']', line)
            if urls:
                # clé : le flux connu s'il existe, sinon le site
                sources[urls[-1] if len(urls) > 1 else urls[0]] = (urls[0], urls[1] if len(urls) > 1 else None)
    return sources


if __name__ == '__main__':
    sources = catalogue(open('index.html', encoding='utf-8').read())
    with cf.ThreadPoolExecutor(12) as pool:
        found = dict(pool.map(check, sources.items()))
    ok = {site: url for site, url in sorted(found.items()) if url}
    print(f'{len(ok)} flux valides sur {len(sources)} sources')
    for site in sorted(set(sources) - set(ok)):
        print('  sans flux :', site)
    if not ok:
        sys.exit('Aucun flux trouvé : feeds.json laissé tel quel.')
    with open('feeds.json', 'w', encoding='utf-8') as f:
        json.dump({'checked': datetime.date.today().isoformat(), 'feeds': ok}, f, ensure_ascii=False, indent=1)
