from partials import *

TOC = [('choose', 'Choose an edition'), ('verify', 'Download and verify'), ('usb', 'Make a bootable USB'),
       ('desktop', 'Install a desktop edition'), ('server', 'Install the server edition'),
       ('updates', 'Updates'), ('apps', 'Flatpak and Snap'), ('tweaks', 'Useful tweaks'), ('help', 'Getting help')]

toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in TOC)

def sec(n, id_, title, inner):
    return f'<section id="{id_}" aria-labelledby="{id_}-h"><h2 id="{id_}-h"><span class="n">{n:02d}</span>{title}</h2>{inner}</section>'

def code(s):
    return f'<div class="code"><pre>{s}</pre></div>'

P = '<span class="p">$ </span>'
def c(t): return f'<span class="c"># {t}</span>'

body = f'''<section class="page-head">
<div class="wrap">
<span class="eyebrow">Install guide</span>
<h1>Installing Raynux</h1>
<p>From download to first boot, for all three editions.</p>
</div>
</section>

<div class="wrap docs">
<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>{toc}</ol>
</nav>
<article class="prose">
{sec(1, 'choose', 'Choose an edition', f"""
<p>All three editions are for 64-bit x86 PCs. They differ in the base they follow and whether they have a desktop.</p>
<div class="edition-pick">
<div><b>Desktop (Stable)</b><span>Debian 13. Changes slowly; security updates install daily.</span></div>
<div><b>Desktop (Rolling)</b><span>Arch Linux. The newest kernel, Plasma and apps, upgraded daily.</span></div>
<div><b>Server</b><span>Debian 13, headless. SSH, firewall and hardening are on from the first boot.</span></div>
</div>
<p>Not sure? Start with <strong>Desktop (Stable)</strong>. Both desktop editions look and work the same.</p>
""")}

{sec(2, 'verify', 'Download and verify', f"""
<p>Get the ISO for your edition from the <a href="/download">download page</a>, together with its <code>SHA256SUMS</code> file. Then check that the download is intact:</p>
{code(f"{c('Linux: in the folder that holds the ISO and SHA256SUMS')}\n{P}sha256sum -c SHA256SUMS --ignore-missing")}
<p>On Windows, run <code>Get-FileHash .\\raynux-*.iso</code> in PowerShell and compare the result with the line in <code>SHA256SUMS</code>. On macOS, use <code>shasum -a 256</code>.</p>
""")}

{sec(3, 'usb', 'Make a bootable USB', f"""
<p>You need a USB stick of at least 4 GB. <strong>Writing the ISO erases everything on it.</strong></p>
<h3>With a graphical tool</h3>
<p>Any tool that writes raw disk images works: GNOME Disks (“Restore Disk Image”), KDE ISO Image Writer, balenaEtcher or Rufus (choose DD mode if it asks). You can also copy the ISO onto a Ventoy stick.</p>
<h3>With dd on Linux</h3>
<p>Find the stick’s device name first, and check it twice: <code>dd</code> overwrites whatever you point it at.</p>
{code(f"{P}lsblk\n{c('replace /dev/sdX with your USB stick, not a partition like /dev/sdX1')}\n{P}sudo dd if=raynux-desktop-debian-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync")}
<div class="callout"><b>Trying it in a VM first?</b> Skip the USB stick and attach the ISO as a virtual CD/DVD drive in GNOME Boxes, virt-manager or VirtualBox. Give the VM at least 2 CPUs, 4 GB of memory and a 25 GB disk, and enable EFI if you can.</div>
""")}

{sec(4, 'desktop', 'Install a desktop edition', f"""
<p>Both desktop editions use the same installer, Calamares, and the same steps.</p>
<ol class="steps">
<li><strong>Boot from the USB stick.</strong> Open your PC’s boot menu (often F12, F11, F8 or Esc right after power-on) and choose the stick. From the Raynux boot menu, pick the default entry.</li>
<li><strong>Try the live session.</strong> You land on a Plasma desktop, logged in as the <code>live</code> user. Nothing is written to your disk yet, so check that Wi-Fi, sound and your display work.</li>
<li><strong>Open “Install Raynux”</strong> from the desktop icon or the application launcher.</li>
<li><strong>Welcome, Location and Keyboard.</strong> Choose your language, time zone and keyboard layout. The installer does not look up your location online.</li>
<li><strong>Partitions.</strong> Erase a disk, install alongside another system, or partition manually. Tick <strong>Encrypt system</strong> for full-disk encryption with LUKS.</li>
<li><strong>Users.</strong> Create your account and password.</li>
<li><strong>Summary.</strong> Check everything, then click <strong>Install</strong>. When it finishes, restart and remove the USB stick.</li>
</ol>
<div class="callout"><b>Firmware entry says “debian”?</b> That’s expected on Desktop (Stable): GRUB is installed to <code>/EFI/debian</code> so Debian’s Secure Boot-signed bootloader works. The GRUB menu itself says Raynux.</div>
<div class="callout warn"><b>Early release.</b> Installing from the ISOs is still being tested. Back up anything important before you install on real hardware.</div>
""")}

{sec(5, 'server', 'Install the server edition', f"""
<p>The server ISO uses the Debian installer with a Raynux preseed. The preseed only answers Raynux-specific questions, so the installer never wipes a disk without asking.</p>
<ol class="steps">
<li><strong>Boot the ISO</strong> and choose <strong>Install</strong> from the boot menu. <strong>Rescue mode</strong> gives you a recovery shell for an existing system.</li>
<li><strong>Answer the installer’s questions:</strong> language, keyboard, time zone, hostname, your user account, and partitioning.</li>
<li><strong>Reboot</strong> into your new server and log in over SSH with the account you created.</li>
</ol>
<h3>What’s already set up</h3>
<ul>
<li>OpenSSH with root login disabled. Password login stays on until you add a key.</li>
<li>The <code>ufw</code> firewall, denying all incoming connections except SSH.</li>
<li>Daily security updates with <code>unattended-upgrades</code>.</li>
<li>Conservative kernel and network hardening in <code>/etc/sysctl.d/90-raynux-hardening.conf</code>.</li>
</ul>
<h3>Switch SSH to keys only</h3>
<p>From your own computer, copy your key to the server, then turn off password logins:</p>
{code(f"{P}ssh-copy-id you@your-server\n{c('on the server:')}\n{P}echo 'PasswordAuthentication no' | sudo tee /etc/ssh/sshd_config.d/10-local.conf\n{P}sudo systemctl reload ssh")}
<p>Files in <code>sshd_config.d</code> are read in order and the first value wins, so <code>10-local.conf</code> overrides the Raynux defaults in <code>50-raynux.conf</code>.</p>
<h3>Open a port</h3>
{code(f"{P}sudo ufw allow 443/tcp\n{P}sudo ufw status")}
""")}

{sec(6, 'updates', 'Updates', f"""
<h3>Stable (Desktop and Server)</h3>
<p><code>unattended-upgrades</code> installs security updates every day. For everything else, use apt as usual:</p>
{code(f"{P}sudo apt update && sudo apt full-upgrade")}
<h3>Rolling (Desktop)</h3>
<p><code>raynux-update.timer</code> runs a full upgrade once a day, but only when the computer is on AC power. It also updates system Flatpaks if Flatpak is installed. To upgrade now, or to see what’s pending:</p>
{code(f"{P}sudo raynux-update\n{P}raynux-update --check")}
<p>Choose how the timer behaves in <code>/etc/raynux/update.conf</code>:</p>
{code(f"{c('install (default): download and install, download: download only, off: do nothing')}\nRAYNUX_UPDATE_MODE=install")}
<div class="callout"><b>Reboot soon after a kernel update.</b> Arch removes the running kernel’s modules, so hardware that needs a module that isn’t loaded yet may not work until you restart.</div>
""")}

{sec(7, 'apps', 'Flatpak and Snap', f"""
<p>Neither is preinstalled, and neither is blocked. Raynux has two opt-in packages in its own repository:</p>
<ul>
<li><code>raynux-flatpak</code>: Flatpak, the Flathub remote (system-wide), and Discover with its Flatpak backend. Discover then also works as a graphical updater.</li>
<li><code>raynux-snap</code>: snapd.</li>
</ul>
{code(f"{c('Stable')}\n{P}sudo apt install raynux-flatpak\n{c('Rolling')}\n{P}sudo pacman -S raynux-flatpak")}
""")}

{sec(8, 'tweaks', 'Useful tweaks', f"""
<h3>Turn file search back on</h3>
<p>Baloo file indexing is off by default. To turn it on, go to System Settings → Search → File Search, or run:</p>
{code(f"{P}balooctl6 enable")}
<h3>Check which Raynux you’re running</h3>
{code(f"{P}cat /etc/os-release")}
<p>You’ll see <code>NAME="Raynux Stable"</code> or <code>NAME="Raynux Rolling"</code>, with <code>ID_LIKE</code> set to <code>debian</code> or <code>arch</code>.</p>
""")}

{sec(9, 'help', 'Getting help', f"""
<p>Found a bug, or something in this guide that doesn’t match what you see? <a href="{REPO}/issues" rel="noopener">Open an issue on GitHub</a>. For anything else, email <a href="mailto:raynet@astermail.org">raynet@astermail.org</a>.</p>
<p>Raynux is based on Debian and Arch Linux, so most of their documentation applies too, including the Debian Administrator’s Handbook and the ArchWiki.</p>
""")}
</article>
</div>'''

HTML = page(title='Install guide', path='/docs', page_key='docs',
            desc='How to download, verify and install Raynux Desktop (Stable or Rolling) and Raynux Server, plus updates, Flatpak and first steps.',
            body=body)
