#!/usr/bin/env python3
"""Tell Bing, Yandex and other IndexNow search engines about new or changed pages.

    python3 scripts/indexnow.py --dry-run       # show what would be sent
    python3 scripts/indexnow.py                 # send every URL in sitemap.xml
    python3 scripts/indexnow.py /mba/ /guides/cat/   # send only these paths

Run it AFTER a deploy is live (the key file must be reachable at the address below).
Google does not use IndexNow: for Google, submit the sitemap and use "Request indexing" in Search Console.
"""
import json, re, sys, urllib.request

HOST = 'admissionaxis.com'
KEY = '63aa30be0e96e717bf33cdb1496f195d'
KEY_URL = 'https://%s/%s.txt' % (HOST, KEY)

def urls_from_sitemap():
    sm = open('sitemap.xml', encoding='utf-8').read()
    return re.findall(r'<loc>([^<]+)</loc>', sm)

def main(argv):
    dry = '--dry-run' in argv
    paths = [a for a in argv if not a.startswith('--')]
    urls = ['https://%s%s' % (HOST, p if p.startswith('/') else '/' + p) for p in paths] or urls_from_sitemap()
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': KEY_URL, 'urlList': urls[:10000]}).encode()
    print('%d URL(s) for %s' % (len(urls), HOST))
    if dry:
        for u in urls: print('  ' + u)
        return 0
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: print('IndexNow replied', r.status)
    except Exception as e:
        print('IndexNow request failed:', e); return 1
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
