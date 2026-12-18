from partials import *

def feature(icon, title, text, i):
    return f'<article class="feature reveal" style="--i:{i}"><div class="ico">{ICON[icon]}</div><h3>{title}</h3><p>{text}</p></article>'

def edition(rel, name, sub, text, specs, i):
    li = ''.join(f'<li><span>{k}</span><span>{v}</span></li>' for k, v in specs)
    return f'''<article class="card edition reveal" style="--i:{i}">
<h3><span class="rel {rel.lower()}">{rel}</span> {name}<small>{sub}</small></h3>
<p>{text}</p>
<ul class="specs">{li}</ul>
</article>'''

def faq(q, a):
    return f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="answer">{a}</div></details>'

IN = ['Plasma desktop', 'File manager', 'Terminal', 'Text editor', 'Archive manager', 'Image viewer',
      'Document viewer', 'Firefox', 'Wi-Fi and Bluetooth', 'Sound', 'Firewall', 'System Settings']
OUT = ['App store', 'Email and calendar suite', 'Phone sync', 'Welcome wizard', 'Games', 'Office suite',
       'Telemetry', 'Background file indexing']

body = f'''<section class="hero">
<div class="rays" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<div class="wrap">
<h1 class="lockup">
{hero_mark()}
<span class="word"><span>Raynux</span></span>
<span class="by">By RayNet</span>
</h1>
<p class="lead">Linux with nothing you didn’t ask for.</p>
<p class="sub">A clean, lightweight desktop and a secure server, with no tracking, no clutter and updates that look after themselves.</p>
<div class="btns">
<a class="btn btn-primary" href="/download">{ICON['download']}Download Raynux</a>
<a class="btn" href="/docs">{ICON['book']}Install guide</a>
</div>
<p class="meta">Free and open source · <a href="{REPO}" rel="noopener">Source on GitHub</a></p>
</div>
</section>

<section class="section" id="editions" aria-labelledby="editions-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Editions</span>
<h2 id="editions-h">Pick your edition</h2>
<p>Stable editions change slowly and stay out of your way. Rolling gets the newest software as soon as it’s out.</p>
</div>
<div class="editions">
{edition('Stable', 'Desktop', 'Based on Debian',
  'A calm, dependable desktop for everyday use. It changes slowly and keeps itself secure.',
  [('Desktop', 'KDE Plasma'), ('Automatic updates', 'Security updates'), ('Best for', 'Most people')], 0)}
{edition('Rolling', 'Desktop', 'Based on Arch Linux',
  'The same desktop, always up to date with the latest apps, drivers and features.',
  [('Desktop', 'KDE Plasma'), ('Automatic updates', 'Everything'), ('Best for', 'Newer hardware, enthusiasts')], 1)}
{edition('Stable', 'Server', 'Based on Debian',
  'A minimal server that’s locked down from the moment it’s installed.',
  [('Desktop', 'None'), ('Automatic updates', 'Security updates'), ('Best for', 'Servers and VPSs')], 2)}
</div>
</div>
</section>

<section class="section" id="debloated" aria-labelledby="debloated-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">Debloated</span>
<h2 id="debloated-h">Only what you need</h2>
<p>Raynux leaves out the extras, so your system stays fast, quiet and easy to understand.</p>
</div>
<div class="features">
{feature('layers', 'Just the essentials', 'A small set of apps that covers the basics, with no app store, mail suite or games preinstalled. Add anything else whenever you want.', 0)}
{feature('eye-off', 'No tracking', 'Nothing on your system reports back. Telemetry is off in the desktop and in Firefox, and the installer doesn’t look up your location or upload logs.', 1)}
{feature('box', 'Your choice of apps', 'Flatpak with the Discover app store, or Snap, are one install away. Neither is forced on you, and neither is blocked.', 2)}
{feature('refresh', 'Automatic updates', 'Stable editions install security updates every day on their own. Rolling installs all updates daily, only while your computer is plugged in. You can change this or turn it off.', 3)}
{feature('shield', 'Secure by default', 'The firewall is on from the start. The server edition also blocks root logins over SSH and comes with safer system settings.', 4)}
{feature('lock', 'Encryption built in', 'Encrypt your whole disk with one tick in the installer. You’ll enter your password each time the computer starts.', 5)}
</div>
<div class="cta cta-after reveal">
{mark('bgmark')}
<div>
<h2>Try it before you install</h2>
<p>Start Raynux from a USB stick and look around. Nothing changes on your computer until you choose to install.</p>
</div>
<div class="btns">
<a class="btn btn-primary" href="/download">{ICON['download']}Download</a>
<a class="btn" href="/docs">{ICON['book']}Read the guide</a>
</div>
</div>
</div>
</section>

<section class="section" aria-labelledby="box-h">
<div class="wrap">
<div class="section-head reveal">
<span class="eyebrow">The desktop</span>
<h2 id="box-h">What’s in the box</h2>
<p>Everything you need on day one, and nothing you’ll want to uninstall. Both desktop editions come with the same apps.</p>
</div>
<div class="split">
<div class="card box reveal" style="--i:0">
<h3><span class="dot"></span>Included</h3>
<p>Ready to use from the first boot.</p>
<ul class="chips">{''.join(f'<li>{x}</li>' for x in IN)}</ul>
</div>
<div class="card box out reveal" style="--i:1">
<h3><span class="dot"></span>Left out</h3>
<p>Still easy to add. File search indexing is off to save battery and disk activity; you can turn it on in System Settings.</p>
<ul class="chips">{''.join(f'<li>{x}</li>' for x in OUT)}</ul>
</div>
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
{faq('Which edition should I pick?', '<p>Most people should pick <strong>Stable Desktop</strong>. Choose <strong>Rolling Desktop</strong> if you want the newest software, or <strong>Stable Server</strong> for a server.</p>')}
{faq('Is Raynux part of Debian or Arch Linux?', '<p>No. Raynux is an independent project built on top of them. It isn’t affiliated with or endorsed by either.</p>')}
{faq('How do automatic updates work?', '<p><strong>Stable Desktop and Stable Server</strong> install security updates automatically every day. Other updates, like new app versions, are up to you: install them with your usual update command or app.</p><p><strong>Rolling Desktop</strong> installs all updates automatically once a day, but only when the computer is plugged in. You can switch it to download only, or turn it off. Restart soon after a kernel update, or some hardware may not work until you do.</p><p>The <a href="/docs#updates">install guide</a> shows how to update by hand and change these settings.</p>')}
{faq('Can I still use apps made for Debian or Arch?', '<p>Yes. Raynux works with the same software and package sources as the system it’s based on.</p>')}
{faq('Can I get an app store?', '<p>Yes. Raynux doesn’t include one, but one command adds Flatpak, the Flathub app catalogue and the Discover app store. Discover can then also install your updates. Prefer Snap? That’s one command too. See <a href="/docs#apps">Getting more apps</a>.</p>')}
{faq('Does Raynux collect any data?', '<p>No. Telemetry is turned off in the KDE desktop and in Firefox, and no usage statistics are collected. The installer doesn’t look up your location online and never uploads logs.</p>')}
{faq('What do I need to run Raynux?', '<p>A 64-bit PC (Intel or AMD) and a USB stick of 4 GB or more. You can also try it in a virtual machine.</p>')}
{faq('Why does my computer’s boot menu say “debian”?', '<p>That’s expected on Stable Desktop. To work with Secure Boot, Raynux uses Debian’s signed bootloader, which always shows up as “debian” in your computer’s boot menu. The menu that appears next says Raynux.</p>')}
{faq('Is Raynux ready for everyday use?', '<p>Not quite yet. Raynux is still new and the installer is being tested. Try it on a spare computer or in a virtual machine first, and <a href="{REPO}/issues" rel="noopener">let us know</a> how it goes.</p>')}
</div>
</div>
</section>'''

HTML = page(title='Raynux', path='/', page_key='home',
            desc='Raynux is a debloated Linux distribution by RayNet: a clean desktop and a secure server, with no tracking and automatic updates.',
            body=body)
