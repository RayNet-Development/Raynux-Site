from partials import *

TOC = [('choose', 'Choose an edition'), ('check', 'Check your download'), ('usb', 'Make a USB stick'),
       ('desktop', 'Install the desktop'), ('server', 'Install the server'), ('updates', 'Updates'),
       ('apps', 'Getting more apps'), ('tips', 'Good to know'), ('help', 'Getting help')]

toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in TOC)

def sec(n, id_, title, inner):
    return f'<section id="{id_}" aria-labelledby="{id_}-h"><h2 id="{id_}-h"><span class="n">{n:02d}</span>{title}</h2>{inner}</section>'

def code(s):
    return f'<div class="code"><pre>{s}</pre></div>'

P = '<span class="p">$ </span>'
def c(t): return f'<span class="c"># {t}</span>'

body = f'''<section class="page-head">
<div class="wrap">
<h1>Installing Raynux</h1>
<p>From download to your new desktop, step by step</p>
</div>
</section>

<div class="wrap docs">
<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>{toc}</ol>
</nav>
<article class="prose">
{sec(1, 'choose', 'Choose an edition', f"""
<div class="edition-pick">
<div><b>{rel("Stable")} Desktop</b><span>Calm and dependable. Security updates install on their own. The best choice for most people.</span></div>
<div><b>{rel("Rolling")} Desktop</b><span>The same desktop, always with the latest software. All updates install on their own.</span></div>
<div><b>{rel("Stable")} Server</b><span>A secure server with no desktop. Security updates install on their own.</span></div>
</div>
<p>All editions need a 64-bit PC (Intel or AMD). Not sure? Go with <strong>Stable Desktop</strong>, then grab it from the <a href="/download">download page</a>.</p>
""")}

{sec(2, 'check', 'Check your download', f"""
<p>This step is optional, but recommended. It confirms the file arrived complete and wasn’t tampered with. Download the <code>SHA256SUMS</code> file along with Raynux, put both in the same folder, and run:</p>
{code(f"{c('Linux')}\n{P}sha256sum -c SHA256SUMS --ignore-missing")}
<p>You should see <strong>OK</strong> next to the file’s name. On Windows, run <code>Get-FileHash</code> on the file in PowerShell; on macOS, run <code>shasum -a 256</code>. Then compare the result with the matching line in <code>SHA256SUMS</code>.</p>
""")}

{sec(3, 'usb', 'Make a USB stick', f"""
<p>You’ll need a USB stick of 4 GB or more. <strong>Everything on it will be erased.</strong></p>
<ol class="steps">
<li>Install a free tool like <strong>balenaEtcher</strong> (Windows, macOS, Linux) or <strong>Rufus</strong> (Windows). On Linux, <strong>GNOME Disks</strong> works too (“Restore Disk Image”).</li>
<li>Choose the Raynux file you downloaded, then choose your USB stick. If Rufus asks, pick <strong>DD mode</strong>.</li>
<li>Click <strong>Flash</strong> or <strong>Start</strong> and wait for it to finish.</li>
</ol>
<h3>Using the command line on Linux</h3>
<p>Find your USB stick’s name with <code>lsblk</code>, then write the file to it. Double-check the name: this erases whatever you point it at.</p>
{code(f"{P}lsblk\n{c('replace /dev/sdX with your USB stick')}\n{P}sudo dd if=raynux-file.iso of=/dev/sdX bs=4M status=progress oflag=sync")}
<div class="callout"><b>Want to try it in a virtual machine?</b> Skip the USB stick and open the downloaded file in an app like VirtualBox or GNOME Boxes. Give it at least 4 GB of memory and a 25 GB disk.</div>
""")}

{sec(4, 'desktop', 'Install the desktop', f"""
<ol class="steps">
<li><strong>Start from the USB stick.</strong> Plug it in, restart, and press the boot menu key as your computer starts (usually F12, F11, F8 or Esc). Choose the USB stick.</li>
<li><strong>Look around.</strong> Raynux opens straight to a desktop you can try. Nothing on your computer changes yet, so check that Wi-Fi, sound and your screen work.</li>
<li><strong>Open “Install Raynux”</strong> from the desktop or the app menu.</li>
<li><strong>Language, time zone and keyboard.</strong> The installer doesn’t look up your location online, so pick your time zone yourself.</li>
<li><strong>Choose where to install.</strong> Erase a disk, install next to another system, or set it up manually. Tick <strong>Encrypt system</strong> to protect your files; you’ll then enter a password every time the computer starts, so don’t lose it.</li>
<li><strong>Create your account</strong> and password.</li>
<li><strong>Check the summary and click Install.</strong> When it’s done, restart and remove the USB stick.</li>
</ol>
<div class="callout"><b>Your computer’s boot menu says “debian”?</b> That’s expected on Stable Desktop. To work with Secure Boot, Raynux uses Debian’s signed bootloader, which always shows up under that name. The menu that appears next says Raynux.</div>
<div class="callout warn"><b>Back up first.</b> Raynux is still new and installing is still being tested. Save anything important before installing on a computer you rely on.</div>
""")}

{sec(5, 'server', 'Install the server', f"""
<ol class="steps">
<li><strong>Start from the USB stick</strong> (or attach the file to your VPS) and choose <strong>Install</strong>. <strong>Rescue mode</strong> in the same menu helps you repair an existing system.</li>
<li><strong>Answer the questions:</strong> language, keyboard, time zone, a name for the server, your account, and which disk to use. The installer always asks before erasing a disk.</li>
<li><strong>Restart</strong> and connect over SSH with the account you created.</li>
</ol>
<h3>What’s already set up</h3>
<ul>
<li><strong>Firewall on.</strong> All incoming connections are blocked except SSH.</li>
<li><strong>SSH ready.</strong> Logging in as root is blocked. Password logins work until you switch to a key (below).</li>
<li><strong>Automatic security updates</strong> every day. Other updates are up to you.</li>
<li><strong>Safer system settings</strong> that make common attacks harder.</li>
</ul>
<h3>Recommended: log in with a key</h3>
<p>Keys are much safer than passwords. From your own computer, copy your key to the server:</p>
{code(f"{P}ssh-copy-id you@your-server")}
<p>Check that you can log in without a password. Then, on the server, turn password logins off:</p>
{code(f"{P}echo 'PasswordAuthentication no' | sudo tee /etc/ssh/sshd_config.d/10-local.conf\n{P}sudo systemctl reload ssh")}
<p>Put your own SSH settings in that <code>10-local.conf</code> file. It’s read before Raynux’s defaults, so your settings take priority, and updates won’t overwrite them.</p>
<h3>Let other traffic in</h3>
<p>The firewall blocks everything except SSH, so open the ports your services need. For a website:</p>
{code(f"{P}sudo ufw allow 80/tcp\n{P}sudo ufw allow 443/tcp\n{P}sudo ufw status")}
""")}

{sec(6, 'updates', 'Updates', f"""
<h3>Stable Desktop and Stable Server</h3>
<p><strong>Security updates install automatically</strong> every day. Everything else, like new app versions, is up to you. To install all available updates:</p>
{code(f"{P}sudo apt update && sudo apt full-upgrade")}
<p>If you’ve added the Discover app store (see <a href="#apps">Getting more apps</a>), you can also update from there.</p>

<h3>Rolling Desktop</h3>
<p><strong>All updates install automatically</strong> once a day, including Flatpak apps if you use them. A few rules keep this safe:</p>
<ul>
<li>It only runs while the computer is <strong>plugged in</strong>, never on battery.</li>
<li>It starts about 15 minutes after you turn the computer on, then once a day. If the computer was off, it catches up next time.</li>
<li>It runs at low priority, so it won’t slow you down.</li>
</ul>
<p>To update right away, or just see what’s waiting:</p>
{code(f"{P}sudo raynux-update\n{P}raynux-update --check")}
<p>You can change how automatic updates behave in <code>/etc/raynux/update.conf</code>. Set <code>RAYNUX_UPDATE_MODE</code> to one of:</p>
<ul>
<li><code>install</code> (the default): download and install updates.</li>
<li><code>download</code>: only download them, so you can install them yourself with <code>sudo raynux-update</code>.</li>
<li><code>off</code>: no automatic updates.</li>
</ul>
<div class="callout warn"><b>Restart after a kernel update.</b> On Rolling, a new kernel replaces the old one straight away. Until you restart, devices you plug in, like a USB drive or a new peripheral, may not work.</div>
""")}

{sec(7, 'apps', 'Getting more apps', f"""
<p>Raynux doesn’t come with an app store, so nothing extra runs in the background. When you want one, one command adds <strong>Flatpak</strong>, the <strong>Flathub</strong> app catalogue and the <strong>Discover</strong> app store. Discover can then also install your system updates.</p>
{code(f"{c('Stable')}\n{P}sudo apt install raynux-flatpak\n{c('Rolling')}\n{P}sudo pacman -S raynux-flatpak")}
<p>Prefer <strong>Snap</strong>? Install it the same way:</p>
{code(f"{c('Stable')}\n{P}sudo apt install raynux-snap\n{c('Rolling')}\n{P}sudo pacman -S raynux-snap")}
<p>You can also install any app from the normal Debian or Arch software sources with <code>apt</code> or <code>pacman</code>.</p>
""")}

{sec(8, 'tips', 'Good to know', f"""
<h3>More wallpapers</h3>
<p>Raynux comes with one wallpaper, also called Raynux. Four more are available as an optional extra: <strong>Rays</strong>, <strong>Tide</strong>, <strong>Ridges</strong> and <strong>Mist</strong>, a light one. To add them:</p>
{code(f"{c('Stable')}\n{P}sudo apt install raynux-wallpapers-extra\n{c('Rolling')}\n{P}sudo pacman -S raynux-wallpapers-extra")}
<p>Then right-click the desktop, choose <strong>Desktop and Wallpaper</strong>, and pick one. They show up as Raynux Rays, Raynux Tide, Raynux Ridges and Raynux Mist.</p>
<h3>File search is off</h3>
<p>To save battery and disk activity, the desktop doesn’t index your files in the background, so searching file contents won’t find much. To turn it on, open System Settings → Search → File Search, or run:</p>
{code(f"{P}balooctl6 enable")}
<h3>The firewall is on</h3>
<p>Both desktop editions block incoming connections. If an app needs to accept them, like a game server or file sharing, allow it in System Settings → Firewall.</p>
<h3>Which Raynux am I running?</h3>
{code(f"{P}cat /etc/os-release")}
<p>It says <strong>Raynux Stable</strong> or <strong>Raynux Rolling</strong>. Apps that look for Debian or Arch still recognise the system.</p>
""")}

{sec(9, 'help', 'Getting help', f"""
<p>Something not working, or not matching this guide? <a href="{REPO}/issues" rel="noopener">Let us know on GitHub</a>, or email <a href="mailto:raynet@astermail.org">raynet@astermail.org</a>.</p>
<p>Because Raynux is built on Debian and Arch Linux, most of their guides apply too, including the Debian handbook and the ArchWiki.</p>
""")}
</article>
</div>'''

HTML = page(title='Install guide', path='/docs', page_key='docs',
            desc='How to install Raynux step by step: check your download, make a USB stick, install the desktop or server, and manage updates and apps.',
            body=body)
