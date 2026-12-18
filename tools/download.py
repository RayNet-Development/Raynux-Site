from partials import *

def dl(id_, tag, tagcls, name, sub, text, specs, file, i):
    li = ''.join(f'<li><span>{k}</span><span>{v}</span></li>' for k, v in specs)
    return f'''<article class="card edition reveal" id="{id_}" style="--i:{i}">
<span class="tag {tagcls}">{tag}</span>
<h3>{name}<small>{sub}</small></h3>
<p>{text}</p>
<ul class="specs">{li}</ul>
<div class="btns"><a class="btn btn-primary" href="{RELEASES}" rel="noopener">{ICON['download']}Download ISO</a></div>
<p class="file">{file}</p>
</article>'''

body = f'''<section class="page-head">
<div class="wrap">
<span class="eyebrow">Download</span>
<h1>Get Raynux</h1>
<p>Each edition is one bootable ISO for 64-bit x86 PCs (amd64 / x86_64). Write it to a USB stick, boot from it, and install.</p>
<div class="notice" role="note">{ICON['info']}<p><b>Raynux is in early development.</b> The ISOs build and the desktop editions boot to a live session, but installing is still being tested. Try it in a virtual machine or on a spare disk first.</p></div>
</div>
</section>

<section class="section" aria-labelledby="pick-h">
<div class="wrap">
<h2 class="sr-only" id="pick-h">Choose an edition</h2>
<div class="editions">
{dl('desktop-debian', 'Stable', 'stable', 'Desktop', 'Raynux Stable 13, based on Debian',
    'Debloated KDE Plasma 6 on Debian 13 “trixie”. Boots to a live session with an “Install Raynux” icon.',
    [('Base', 'Debian 13'), ('Desktop', 'KDE Plasma 6'), ('Installer', 'Calamares'), ('Architecture', 'amd64')],
    'raynux-desktop-debian-amd64.hybrid.iso', 0)}
{dl('desktop-arch', 'Rolling', 'rolling', 'Desktop', 'Raynux Rolling, based on Arch Linux',
    'The same curated desktop on Arch Linux, with new kernels, Plasma and apps as soon as Arch ships them.',
    [('Base', 'Arch Linux'), ('Desktop', 'KDE Plasma 6'), ('Installer', 'Calamares'), ('Architecture', 'x86_64')],
    'raynux-desktop-arch-*.iso', 1)}
{dl('server', 'Stable', 'stable', 'Server', 'Raynux Stable 13, based on Debian',
    'Headless Debian with SSH, ufw and sysctl hardening. Installs with the Debian installer and a Raynux preseed.',
    [('Base', 'Debian 13'), ('Desktop', 'None'), ('Installer', 'Debian installer'), ('Architecture', 'amd64')],
    'raynux-server-debian-amd64.hybrid.iso', 2)}
</div>
</div>
</section>

<section class="section" id="verify" aria-labelledby="verify-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Before you boot</span>
<h2 id="verify-h">Three steps to a running system</h2>
</div>
<div class="dl-steps">
<article class="card reveal" style="--i:0">
<h3>Verify the download</h3>
<p>Each ISO comes with a <code>SHA256SUMS</code> file. Put both in one folder and check them:</p>
<div class="code"><pre><span class="p">$ </span>sha256sum -c SHA256SUMS --ignore-missing</pre></div>
<p>You should see <code>OK</code> next to the ISO’s name.</p>
</article>
<article class="card reveal" style="--i:1">
<h3>Write it to USB</h3>
<p>Use any tool that writes raw disk images, such as GNOME Disks, Ventoy or balenaEtcher, or <code>dd</code> on Linux. This erases the USB stick.</p>
<p><a href="/docs#usb">How to write the USB stick</a></p>
</article>
<article class="card reveal" style="--i:2">
<h3>Boot and install</h3>
<p>Boot from the USB stick. The desktop editions open a live Plasma session to try first; the server ISO goes straight to its installer menu.</p>
<p><a href="/docs#desktop">Read the install guide</a></p>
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
<thead><tr><th scope="col"></th><th scope="col">Desktop (Stable)</th><th scope="col">Desktop (Rolling)</th><th scope="col">Server</th></tr></thead>
<tbody>
<tr><td>Identifies as</td><td>Raynux Stable 13</td><td>Raynux Rolling</td><td>Raynux Stable 13</td></tr>
<tr><td>Package manager</td><td><code>apt</code></td><td><code>pacman</code></td><td><code>apt</code></td></tr>
<tr><td>Automatic updates</td><td>Security updates daily</td><td>Full upgrade daily, on AC power</td><td>Security updates daily</td></tr>
<tr><td>Firefox</td><td>Firefox ESR</td><td>Firefox</td><td>—</td></tr>
<tr><td>Text editor</td><td>KWrite</td><td>Kate (includes KWrite)</td><td>—</td></tr>
<tr><td>Disk encryption</td><td>LUKS, in the installer</td><td>LUKS, in the installer</td><td>Debian installer options</td></tr>
<tr><td>Firewall</td><td>ufw + Plasma firewall settings</td><td>ufw + Plasma firewall settings</td><td>ufw, incoming denied except SSH</td></tr>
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
<h2>Build it yourself</h2>
<p>Every package and ISO builds from one repository, in containers. The README has the commands for Debian packages, both Debian ISOs and the Arch repository and ISO.</p>
</div>
<div class="btns">
<a class="btn" href="{REPO}#building" rel="noopener">{ICON['code']}Build from source</a>
<a class="btn" href="{REPO}/releases" rel="noopener">All releases</a>
</div>
</div>
</div>
</section>'''

HTML = page(title='Download', path='/download', page_key='download',
            desc='Download Raynux Desktop (Stable or Rolling) or Raynux Server. Bootable ISOs for 64-bit PCs, with SHA-256 checksums.',
            body=body)
