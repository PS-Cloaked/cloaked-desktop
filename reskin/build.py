#!/usr/bin/env python3
"""Assemble reskin.html from reskin.src.html + parts/*.html.
A part holds <style> blocks, markup (one or more <section class="pg" data-pg="...">), and <script> blocks.
Order follows ORDER; any other part files are appended alphabetically."""
import re, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ['home', 'data-removal', 'identities', 'inbox', 'pay', 'account', 'subscription', 'paywall']
src = open(os.path.join(HERE, 'reskin.src.html'), encoding='utf-8').read()
files = sorted(glob.glob(os.path.join(HERE, 'parts', '*.html')))
key = lambda f: (ORDER.index(os.path.basename(f)[:-5]) if os.path.basename(f)[:-5] in ORDER else 99, f)
styles, pages, scripts = [], [], []
for f in sorted(files, key=key):
    t = open(f, encoding='utf-8').read()
    name = os.path.basename(f)
    st = re.findall(r'<style[^>]*>.*?</style>', t, re.S)
    sc = re.findall(r'<script[^>]*>.*?</script>', t, re.S)
    body = re.sub(r'<style[^>]*>.*?</style>|<script[^>]*>.*?</script>', '', t, flags=re.S).strip()
    styles.append('<!-- part: %s -->\n%s' % (name, '\n'.join(st)))
    pages.append('<!-- part: %s -->\n%s' % (name, body))
    scripts.append('<!-- part: %s -->\n%s' % (name, '\n'.join(sc)))
out = src.replace('<!--PART-STYLES-->', '\n'.join(styles)).replace('<!--PART-PAGES-->', '\n'.join(pages)).replace('<!--PART-OVERLAYS-->', '').replace('<!--PART-SCRIPTS-->', '\n'.join(scripts))
dst = os.path.join(os.path.dirname(HERE), 'reskin.html')
tmp = dst + '.tmp'
open(tmp, 'w', encoding='utf-8').write(out); os.replace(tmp, dst)
print('built', dst, len(files), 'parts')
