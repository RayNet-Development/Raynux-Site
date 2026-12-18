import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from partials import *
import home, download, docs
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lost = f'''<section class="lost"><div class="wrap">
{hero_mark()}
<h1>Lost at sea</h1>
<p>There’s nothing at this address. It may have moved, or the link is wrong.</p>
<div class="btns"><a class="btn btn-primary" href="/">Back to Raynux</a><a class="btn" href="/docs">Install guide</a></div>
</div></section>'''
pages = {
  'index.html': home.HTML, 'download.html': download.HTML, 'docs.html': docs.HTML,
  '404.html': page(title='Page not found', path='/404', page_key='', desc='This page does not exist.', body=lost,
                   extra_head='\n<meta name="robots" content="noindex">'),
}
for name, html in pages.items():
    open(os.path.join(OUT, name), 'w').write(html)
    print(name, len(html))
