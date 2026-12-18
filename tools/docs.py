from partials import *

TOC = [('choose', 'Choose an edition'), ('usb', 'Make a USB stick'), ('desktop', 'Install the desktop'),
       ('server', 'Install the server'), ('updates', 'Updates'), ('apps', 'Getting more apps'), ('help', 'Getting help')]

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
<p>From download to your new desktop, step by step.</p>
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
<div><b>Stable Desktop</b><span>Calm and dependable. The best choice for most people.</span></div>
<div><b>Rolling Desktop</b><span>The same desktop, always with the latest software.</span></div>
<div><b>Stable Server</b><span>A secure server with no desktop.</span></div>
</div>
<p>Not sure? Go with <strong>Stable Desktop</strong>. Then grab it from the <a href="/download">download page</a>.</p>
""")}

{sec(2, 'usb', 'Make a USB stick', f"""
<p>You’ll need a USB stick of 4 GB or more. <strong>Everything on it will be erased.</strong></p>
<ol class="steps">
<li>Install a free tool like <strong>balenaEtcher</strong> (Windows, macOS, Linux) or <strong>Rufus</strong> (Windows).</li>
<li>Choose the Raynux file you downloaded, then choose your USB stick.</li>
<li>Click <strong>Flash</strong> or <strong>Start</strong> and wait for it to finish.</li>
</ol>
<div class="callout"><b>Want to try it in a virtual machine?</b> Skip the USB stick and open the downloaded file in an app like VirtualBox or GNOME Boxes.</div>
""")}

{sec(3, 'desktop', 'Install the desktop', f"""
<ol class="steps">
<li><strong>Start from the USB stick.</strong> Plug it in, restart, and press the boot menu key as your computer starts (usually F12, F11 or Esc). Choose the USB stick.</li>
<li><strong>Look around.</strong> Raynux opens straight to a desktop you can try. Nothing on your computer changes yet, so check that Wi-Fi and sound work.</li>
<li><strong>Open “Install Raynux”</strong> from the desktop.</li>
<li><strong>Follow the steps.</strong> Pick your language, time zone and keyboard, choose where to install, and create your account. Tick <strong>Encrypt system</strong> if you want to protect your files with a password.</li>
<li><strong>Restart</strong> when it’s done, and remove the USB stick.</li>
</ol>
<div class="callout warn"><b>Back up first.</b> Raynux is still new, so save anything important before installing on a computer you rely on.</div>
""")}

{sec(4, 'server', 'Install the server', f"""
<ol class="steps">
<li><strong>Start from the USB stick</strong> (or attach the file to your VPS) and choose <strong>Install</strong>.</li>
<li><strong>Answer the questions:</strong> language, time zone, a name for the server, your account and which disk to use.</li>
<li><strong>Restart</strong> and connect over SSH with the account you created.</li>
</ol>
<p>The server comes ready to go: a firewall is on, only SSH is let in, and security updates install automatically.</p>
<h3>Recommended: log in with a key</h3>
<p>Keys are safer than passwords. From your own computer, run:</p>
{code(f"{P}ssh-copy-id you@your-server")}
<p>Once that works, you can turn password logins off on the server:</p>
{code(f"{P}echo 'PasswordAuthentication no' | sudo tee /etc/ssh/sshd_config.d/10-local.conf\n{P}sudo systemctl reload ssh")}
<h3>Let other traffic in</h3>
<p>Running a website? Open the port it needs, for example:</p>
{code(f"{P}sudo ufw allow 443/tcp")}
""")}

{sec(5, 'updates', 'Updates', f"""
<p>Raynux updates itself in the background, so there’s nothing you need to do. If you’d like to update right away:</p>
{code(f"{c('Stable')}\n{P}sudo apt update && sudo apt full-upgrade\n{c('Rolling')}\n{P}sudo raynux-update")}
<div class="callout"><b>On Rolling,</b> restart soon after a big update so everything keeps working smoothly.</div>
""")}

{sec(6, 'apps', 'Getting more apps', f"""
<p>Raynux doesn’t come with an app store, but you can add one in a single step. This installs Flatpak and the Discover app store:</p>
{code(f"{c('Stable')}\n{P}sudo apt install raynux-flatpak\n{c('Rolling')}\n{P}sudo pacman -S raynux-flatpak")}
<p>Prefer Snap? Install <code>raynux-snap</code> the same way.</p>
""")}

{sec(7, 'help', 'Getting help', f"""
<p>Something not working, or not matching this guide? <a href="{REPO}/issues" rel="noopener">Let us know on GitHub</a>, or email <a href="mailto:raynet@astermail.org">raynet@astermail.org</a>.</p>
<p>Because Raynux is built on Debian and Arch Linux, their guides and forums can help too.</p>
""")}
</article>
</div>'''

HTML = page(title='Install guide', path='/docs', page_key='docs',
            desc='How to install Raynux, step by step: make a USB stick, install the desktop or server, and get more apps.',
            body=body)
