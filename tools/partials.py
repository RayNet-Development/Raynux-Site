import json, os
B = os.path.dirname(__file__)
M = json.load(open(os.path.join(B, 'mark.json')))  # RayNet logo path, split into its three parts

REPO = 'https://github.com/RayNet-Development/RayNux'
RELEASES = REPO + '/releases/latest'
SITE = 'https://linux.raynet.lol'

SPRITE = f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
<symbol id="mark" viewBox="0 0 295 294"><path fill="currentColor" d="{M['d']}"/></symbol>
</svg>'''

def hero_mark(cls='mark'):
    strokes = [
        [('M127 305 C130 240 132 185 150 155 L292 -5', 95), ('M-8 207 L118 160 C135 154 145 150 160 138 L292 -5', 95)],
        [('M-8 104 L118 125 C132 125 140 110 147 92 L196 5', 90)],
        [('M250 305 L172 178 C164 165 168 158 185 150 L296 88', 95)],
    ]
    masks = ''.join(
        f'<mask id="hm{i}" maskUnits="userSpaceOnUse" x="-20" y="-20" width="340" height="340">'
        + ''.join(f'<path class="stroke" pathLength="1" stroke-width="{w}" d="{p}"/>' for p, w in s)
        + '</mask>' for i, s in enumerate(strokes))
    paths = ''.join(f'<path fill="currentColor" mask="url(#hm{i})" d="{p}"/>' for i, p in enumerate(M['subs']))
    return f'<svg class="{cls}" data-animate viewBox="0 0 295 294" aria-hidden="true" focusable="false"><defs>{masks}</defs>{paths}</svg>'

def mark(cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="0 0 295 294" aria-hidden="true" focusable="false"><use href="#mark"/></svg>'

ICON = {
    'download': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 19.5h14"/></svg>',
    'book': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/></svg>',
    'code': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8.5 7-5 5 5 5m7-10 5 5-5 5M13.5 4.5l-3 15"/></svg>',
    'info': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.6v.1"/></svg>',
    'layers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3.5 8.5 4.5-8.5 4.5L3.5 8z"/><path d="m3.5 12 8.5 4.5 8.5-4.5"/><path d="m3.5 16 8.5 4.5 8.5-4.5"/></svg>',
    'eye-off': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 3.5l17 17"/><path d="M10.2 5.2A9.8 9.8 0 0 1 12 5c5 0 8.5 4.5 9.5 7a13 13 0 0 1-2.6 3.7M6.4 6.5C4.4 7.8 3 9.9 2.5 12c1 2.5 4.5 7 9.5 7a9.4 9.4 0 0 0 4.6-1.2"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/></svg>',
    'box': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 7.5 12 3 3.5 7.5v9L12 21l8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/></svg>',
    'refresh': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8 8 0 0 0-14.3-4.9L4 8m0-4v4h4M4 13a8 8 0 0 0 14.3 4.9L20 16m0 4v-4h-4"/></svg>',
    'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.2 7.5 9.5 4.4-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/></svg>',
    'lock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3M12 14.5v2"/></svg>',
}

def rel(r):
    return f'<span class="rel {r.lower()}">{r}</span>'

NAV = [('/#editions', 'Editions', 'home-ed'), ('/download', 'Download', 'download'), ('/docs', 'Install guide', 'docs')]

def header(page):
    cur = ' aria-current="page"'
    items = ''.join(
        '<li><a href="%s"%s>%s</a></li>' % (h, cur if key == page else '', t) for h, t, key in NAV)
    items += f'<li><a class="ext" href="{REPO}" rel="noopener">GitHub</a></li>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<nav class="wrap" aria-label="Main">
<a class="lockup-inline" href="/" aria-label="Raynux home">{mark()}<span><b>Raynux</b><small>By RayNet</small></span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links"><span></span><span class="sr-only">Menu</span></button>
<ul class="nav-links" id="nav-links">{items}</ul>
</nav>
</header>'''

FOOTER = f'''<footer class="site-footer">
<div class="wrap">
<div class="foot">
<div class="about">
<a class="lockup-small" href="/" aria-label="Raynux home">{mark()}<b>Raynux</b><small>By RayNet</small></a>
<p>A debloated Linux distribution in three editions. Raynux is part of the <a href="https://raynet.lol">RayNet</a> network.</p>
</div>
<div><h2>Raynux</h2><ul>
<li><a href="/#editions">Editions</a></li>
<li><a href="/download">Download</a></li>
<li><a href="/docs">Install guide</a></li>
<li><a href="/#faq">FAQ</a></li>
</ul></div>
<div><h2>Project</h2><ul>
<li><a href="{REPO}" rel="noopener">Source code</a></li>
<li><a href="{REPO}/releases" rel="noopener">Releases</a></li>
<li><a href="{REPO}/issues" rel="noopener">Report an issue</a></li>
<li><a href="{REPO}/blob/main/LICENSE" rel="noopener">License (GPL-3.0+)</a></li>
</ul></div>
<div><h2>RayNet</h2><ul>
<li><a href="https://raynet.lol">RayNet</a></li>
<li><a href="https://vanguard.raynet.lol">Vanguard</a></li>
<li><a href="mailto:raynet@astermail.org">Contact</a></li>
</ul></div>
</div>
<div class="legal">
<p>Raynux is an independent project based on Debian and Arch Linux, and is not affiliated with or endorsed by either.</p>
<p>The RayNet logo is RayNet artwork.</p>
</div>
</div>
</footer>'''

def page(*, title, desc, path, page_key, body, extra_head=''):
    full = 'Raynux: a debloated Linux distribution' if path == '/' else f'{title} · Raynux'
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0d10">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Raynux">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/hanken-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>{extra_head}
</head>
<body>
{SPRITE}
{header(page_key)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
'''
