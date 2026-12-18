from partials import *

def feature(icon, title, text, i):
    return f'<article class="feature reveal" style="--i:{i}"><div class="ico">{ICON[icon]}</div><h3>{title}</h3><p>{text}</p></article>'

def edition(tag, tagcls, name, sub, text, specs, file, i):
    li = ''.join(f'<li><span>{k}</span><span>{v}</span></li>' for k, v in specs)
    return f'''<article class="card edition reveal" style="--i:{i}">
<span class="tag {tagcls}">{tag}</span>
<h3>{name}<small>{sub}</small></h3>
<p>{text}</p>
<ul class="specs">{li}</ul>
<div class="btns"><a class="btn btn-sm" href="/download#{file[0]}">{ICON['download']}Download</a></div>
<p class="file">{file[1]}</p>
</article>'''

def faq(q, a):
    return f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="answer">{a}</div></details>'

IN = ['Plasma 6', 'SDDM', 'Dolphin', 'Konsole', 'KWrite / Kate', 'Ark', 'Gwenview', 'Okular',
      'Firefox', 'PipeWire', 'NetworkManager', 'Bluetooth', 'Firewall (ufw)', 'System Settings', 'About this System']
OUT = ['Discover', 'KMail &amp; Kontact', 'Akonadi', 'KDE Connect', 'Welcome wizard', 'Games', 'Office suite',
       'Telemetry', 'popularity-contest', 'File indexing (off)']

body = f'''<section class="hero">
<div class="rays" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<div class="wrap">
<h1 class="lockup">
{hero_mark()}
<span class="word"><span>Raynux</span></span>
<span class="by">By RayNet</span>
</h1>
<p class="lead">Linux with nothing you didn’t ask for.</p>
<p class="sub">A stripped-back KDE Plasma desktop on Debian or Arch, and a hardened Debian server. No telemetry, no preinstalled extras, and updates that install themselves.</p>
<div class="btns">
<a class="btn btn-primary" href="/download">{ICON['download']}Download Raynux</a>
<a class="btn" href="/docs">{ICON['book']}Install guide</a>
</div>
<p class="meta">Free and open source · GPL-3.0-or-later · <a href="{REPO}" rel="noopener">Source on GitHub</a></p>
</div>
</section>

<section class="section" id="editions" aria-labelledby="editions-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Editions</span>
<h2 id="editions-h">Three editions, two bases</h2>
<p>Pick the release model you want. Stable editions follow Debian 13 “trixie”; Rolling follows Arch Linux.</p>
</div>
<div class="editions">
{edition('Stable', 'stable', 'Desktop', 'Raynux Stable 13, based on Debian',
  'The debloated Plasma 6 desktop on Debian stable. Changes slowly, gets security updates every day.',
  [('Base', 'Debian 13 “trixie”'), ('Desktop', 'KDE Plasma 6'), ('Installer', 'Calamares'), ('Updates', 'unattended-upgrades')],
  ('desktop-debian', 'raynux-desktop-debian-amd64.hybrid.iso'), 0)}
{edition('Rolling', 'rolling', 'Desktop', 'Raynux Rolling, based on Arch Linux',
  'The same curated desktop on Arch, with the newest kernel, Plasma and apps as soon as they ship.',
  [('Base', 'Arch Linux'), ('Desktop', 'KDE Plasma 6'), ('Installer', 'Calamares'), ('Updates', 'raynux-update, daily')],
  ('desktop-arch', 'raynux-desktop-arch-*.iso'), 1)}
{edition('Stable', 'stable', 'Server', 'Raynux Stable 13, based on Debian',
  'A headless Debian base with SSH, a firewall and kernel hardening set up before your first login.',
  [('Base', 'Debian 13 “trixie”'), ('Desktop', 'None (headless)'), ('Installer', 'Debian installer'), ('Updates', 'unattended-upgrades')],
  ('server', 'raynux-server-debian-amd64.hybrid.iso'), 2)}
</div>
</div>
</section>

<section class="section" id="debloated" aria-labelledby="debloated-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Debloated</span>
<h2 id="debloated-h">What “debloated” means here</h2>
<p>Raynux leaves out the parts you didn’t ask for. Everything that’s left is something you’d install anyway.</p>
</div>
<div class="features">
{feature('layers', 'Only the essentials', 'Plasma is built from <code>plasma-desktop</code> and a short curated list, never the full meta-packages. Debian installs skip recommends.', 0)}
{feature('eye-off', 'No telemetry', 'KDE feedback is switched off system-wide, Firefox telemetry and studies are disabled by policy, and the installer makes no GeoIP lookups.', 1)}
{feature('box', 'Flatpak and Snap, if you want them', 'Neither is preinstalled and neither is blocked. <code>raynux-flatpak</code> adds Flathub and Discover; <code>raynux-snap</code> adds snapd.', 2)}
{feature('refresh', 'Updates without an app store', 'Stable editions apply security updates daily. Rolling runs <code>raynux-update</code> on a daily timer, only when you’re on AC power.', 3)}
{feature('shield', 'Hardened server defaults', 'Root SSH login is off, the firewall denies everything incoming except SSH, and conservative kernel and network sysctls are applied.', 4)}
{feature('lock', 'Encrypted installs', 'The desktop installer offers full-disk encryption with LUKS, and the boot splash asks for your passphrase.', 5)}
</div>
</div>
</section>

<section class="section" aria-labelledby="box-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">The desktop</span>
<h2 id="box-h">In the box, and left out</h2>
<p>Both desktop editions ship the same short list of apps. File indexing (Baloo) is off by default.</p>
</div>
<div class="split">
<div class="card box reveal" style="--i:0">
<h3><span class="dot"></span>Included</h3>
<p>Enough for a working desktop on first boot.</p>
<ul class="chips">{''.join(f'<li>{x}</li>' for x in IN)}</ul>
</div>
<div class="card box out reveal" style="--i:1">
<h3><span class="dot"></span>Not included</h3>
<p>Everything here is still available from the repositories.</p>
<ul class="chips">{''.join(f'<li>{x}</li>' for x in OUT)}</ul>
</div>
</div>
</div>
</section>

<section class="section" aria-labelledby="look-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">The look</span>
<h2 id="look-h">Sea and sky</h2>
<p>The Raynux wallpaper and colours carry from the boot menu through the login screen to the desktop. Four more wallpapers come in <code>raynux-wallpapers-extra</code>.</p>
</div>
<figure class="showcase">
<img src="/assets/img/wallpaper.webp" width="1600" height="1066" alt="The default Raynux wallpaper: the RayNet logo above a calm sea, with mountains on the horizon under an overcast sky." loading="lazy" decoding="async">
<figcaption><b>Default wallpaper</b><span>Login screen, lock screen, installer, GRUB</span></figcaption>
</figure>
<div class="thumbs">
<figure class="reveal" style="--i:0"><div class="img"><img src="/assets/img/rays.webp" width="960" height="540" alt="Rays: soft beams of light on deep teal" loading="lazy" decoding="async"></div><figcaption>Rays</figcaption></figure>
<figure class="reveal" style="--i:1"><div class="img"><img src="/assets/img/tide.webp" width="960" height="540" alt="Tide: layered waves in teal tones" loading="lazy" decoding="async"></div><figcaption>Tide</figcaption></figure>
<figure class="reveal" style="--i:2"><div class="img"><img src="/assets/img/ridges.webp" width="960" height="540" alt="Ridges: stacked mountain ridges in blue" loading="lazy" decoding="async"></div><figcaption>Ridges</figcaption></figure>
<figure class="reveal" style="--i:3"><div class="img"><img src="/assets/img/mist.webp" width="960" height="540" alt="Mist: a light, misty variant" loading="lazy" decoding="async"></div><figcaption>Mist (light)</figcaption></figure>
</div>
</div>
</section>

<section class="section" id="faq" aria-labelledby="faq-h">
<div class="wrap">
<div class="section-head center reveal">
<span class="eyebrow">Questions</span>
<h2 id="faq-h">Frequently asked</h2>
</div>
<div class="faq reveal">
{faq('Which edition should I pick?', '<p>For a desktop that changes rarely and just keeps working, pick <strong>Desktop (Stable)</strong>. If you want the newest kernel, Plasma and drivers, pick <strong>Desktop (Rolling)</strong>. For a headless machine or a VPS, pick <strong>Server</strong>.</p>')}
{faq('Is Raynux affiliated with Debian or Arch Linux?', '<p>No. Raynux is an independent project based on Debian and on Arch Linux. It is not affiliated with or endorsed by either project, and uses neither project’s logos.</p>')}
{faq('Will software made for Debian or Arch work?', '<p>Yes. Installed systems identify as <code>raynux</code> with <code>ID_LIKE=debian</code> or <code>ID_LIKE=arch</code>, so tools that look for the base distribution keep working, and you use the normal <code>apt</code> or <code>pacman</code> repositories.</p>')}
{faq('Can I install Flatpak, Snap or Discover?', '<p>Yes. Nothing is pinned or blocked. Install <code>raynux-flatpak</code> for Flatpak, Flathub and Discover (which then also works as a graphical updater), or <code>raynux-snap</code> for snapd.</p>')}
{faq('Does Raynux collect any data?', '<p>No. KDE’s user feedback is disabled system-wide, Firefox telemetry and studies are turned off by policy, popularity-contest is never installed, and the installer does no GeoIP lookups and has no log upload.</p>')}
{faq('Why does my firmware boot menu say “debian”?', '<p>On the Stable desktop, the installer puts GRUB in <code>/EFI/debian</code>, because Debian’s Secure Boot-signed GRUB expects that path. The GRUB menu itself shows Raynux.</p>')}
{faq('Is Raynux ready for everyday use?', '<p>Raynux is young. All three ISOs build automatically, and both desktop ISOs boot to a live Plasma session. Installing from the ISOs is still being tested, so try it in a virtual machine or on a spare disk first, and <a href="{REPO}/issues" rel="noopener">report what you find</a>.</p>')}
</div>
</div>
</section>

<section class="section">
<div class="wrap">
<div class="cta reveal">
{mark('bgmark')}
<div>
<h2>Try Raynux in a live session</h2>
<p>Boot a desktop ISO from USB to try Plasma before you install. Nothing touches your disk until you start the installer.</p>
</div>
<div class="btns">
<a class="btn btn-primary" href="/download">{ICON['download']}Download</a>
<a class="btn" href="/docs">{ICON['book']}Read the guide</a>
</div>
</div>
</div>
</section>'''

HTML = page(title='Raynux', path='/', page_key='home',
            desc='Raynux is a debloated Linux distribution by RayNet: a minimal KDE Plasma desktop on Debian or Arch, and a hardened Debian server. No telemetry.',
            body=body)
