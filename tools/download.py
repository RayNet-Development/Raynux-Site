from partials import *

def dl(id_, rel, name, sub, text, specs, i):
    li = ''.join(f'<li><span>{k}</span><span>{v}</span></li>' for k, v in specs)
    return f'''<article class="card edition reveal" id="{id_}" style="--i:{i}">
<h3><span class="rel {rel.lower()}">{rel}</span> {name}<small>{sub}</small></h3>
<p>{text}</p>
<ul class="specs">{li}</ul>
<div class="btns"><a class="btn btn-primary" href="{RELEASES}" rel="noopener">{ICON['download']}Download</a></div>
</article>'''

body = f'''<section class="page-head">
<div class="wrap">
<span class="eyebrow">Download</span>
<h1>Get Raynux</h1>
<p>Pick an edition, put it on a USB stick, and start your computer from it. You’ll need a 64-bit PC (Intel or AMD) and a USB stick of 4 GB or more.</p>
<div class="notice" role="note">{ICON['info']}<p><b>Raynux is still new.</b> It’s a good idea to try it on a spare computer or in a virtual machine before installing it on your main one.</p></div>
</div>
</section>

<section class="section" aria-labelledby="pick-h">
<div class="wrap">
<h2 class="sr-only" id="pick-h">Choose an edition</h2>
<div class="editions">
{dl('desktop-debian', 'Stable', 'Desktop', 'Based on Debian',
    'A calm, dependable desktop. The best choice for most people.',
    [('Desktop', 'KDE Plasma'), ('Try before installing', 'Yes'), ('Best for', 'Everyday use')], 0)}
{dl('desktop-arch', 'Rolling', 'Desktop', 'Based on Arch Linux',
    'The same desktop, always up to date with the latest software.',
    [('Desktop', 'KDE Plasma'), ('Try before installing', 'Yes'), ('Best for', 'Newer hardware')], 1)}
{dl('server', 'Stable', 'Server', 'Based on Debian',
    'A minimal, secure server with no desktop.',
    [('Desktop', 'None'), ('Try before installing', 'No'), ('Best for', 'Servers and VPSs')], 2)}
</div>
</div>
</section>

<section class="section" id="verify" aria-labelledby="verify-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Next steps</span>
<h2 id="verify-h">From download to desktop</h2>
</div>
<div class="dl-steps">
<article class="card reveal" style="--i:0">
<h3>Check the download</h3>
<p>Recommended. Each download comes with a <code>SHA256SUMS</code> file that proves it arrived complete and untouched.</p>
<p><a href="/docs#check">How to check it</a></p>
</article>
<article class="card reveal" style="--i:1">
<h3>Put it on a USB stick</h3>
<p>Use a free tool like balenaEtcher or Rufus to copy the download onto a USB stick. This erases whatever is on the stick.</p>
<p><a href="/docs#usb">How to make the USB stick</a></p>
</article>
<article class="card reveal" style="--i:2">
<h3>Start from the USB stick</h3>
<p>Restart your computer and choose the USB stick from its boot menu. The desktop editions let you try Raynux first.</p>
<p><a href="/docs#desktop">How to start from USB</a></p>
</article>
<article class="card reveal" style="--i:3">
<h3>Install</h3>
<p>When you’re ready, open the installer and follow the steps. It takes a few minutes.</p>
<p><a href="/docs">Read the install guide</a></p>
</article>
</div>
</div>
</section>

<section class="section" aria-labelledby="compare-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Compare</span>
<h2 id="compare-h">How the editions differ</h2>
</div>
<div class="table-wrap reveal">
<table>
<thead><tr><th scope="col"></th><th scope="col">Stable Desktop</th><th scope="col">Rolling Desktop</th><th scope="col">Stable Server</th></tr></thead>
<tbody>
<tr><td>Based on</td><td>Debian</td><td>Arch Linux</td><td>Debian</td></tr>
<tr><td>New software</td><td>Tested and steady</td><td>As soon as it’s out</td><td>Tested and steady</td></tr>
<tr><td>Installed automatically</td><td>Security updates, daily</td><td>All updates, daily, when plugged in</td><td>Security updates, daily</td></tr>
<tr><td>Other updates</td><td>When you choose</td><td>Included above</td><td>When you choose</td></tr>
<tr><td>Desktop and apps</td><td>Yes</td><td>Yes</td><td>No</td></tr>
<tr><td>Disk encryption</td><td>Optional, in the installer</td><td>Optional, in the installer</td><td>Optional, in the installer</td></tr>
<tr><td>Firewall</td><td>On, blocks incoming connections</td><td>On, blocks incoming connections</td><td>On, only SSH allowed in</td></tr>
<tr><td>Try before installing</td><td>Yes</td><td>Yes</td><td>No</td></tr>
</tbody>
</table>
</div>
</div>
</section>

<section class="section">
<div class="wrap">
<div class="cta reveal">
{mark('bgmark')}
<div>
<h2>Prefer to build it yourself?</h2>
<p>Raynux is open source. Everything you need to build it is on GitHub.</p>
</div>
<div class="btns">
<a class="btn" href="{REPO}" rel="noopener">{ICON['code']}View on GitHub</a>
<a class="btn" href="{REPO}/releases" rel="noopener">All releases</a>
</div>
</div>
</div>
</section>'''

HTML = page(title='Download', path='/download', page_key='download',
            desc='Download Raynux: Stable Desktop, Rolling Desktop or Stable Server, for 64-bit PCs.',
            body=body)
