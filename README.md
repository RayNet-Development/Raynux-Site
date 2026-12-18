# Raynux website

The website for [Raynux](https://github.com/RayNet-Development/RayNux), the debloated Linux distribution by RayNet. It is a static site with no build step on Vercel.

| Page | File |
|---|---|
| Home (editions, features, FAQ) | `index.html` |
| Download | `download.html` (served at `/download`) |
| Install guide | `docs.html` (served at `/docs`) |
| Not found | `404.html` |

Styles are in `assets/css/site.css` and the small progressive-enhancement script is in `assets/js/site.js`. The site works without JavaScript and respects `prefers-reduced-motion`.

## Editing

The HTML pages are generated from `tools/`, so the shared header, footer and logo stay in sync. Edit the Python files there, then rebuild:

```bash
python3 tools/build.py
```

Commit the regenerated HTML. Vercel serves the files as they are.

| Change | File |
|---|---|
| Header, footer, logo, icons, `<head>` | `tools/partials.py` |
| Home page | `tools/home.py` |
| Download page | `tools/download.py` |
| Install guide | `tools/docs.py` |

The download buttons point to the latest GitHub release (`RELEASES` in `tools/partials.py`).

## Deploying on Vercel

Import the repository with the **Other** framework preset. Leave the build command and output directory empty. `vercel.json` enables clean URLs (`/download`, `/docs`) and sets security headers and font caching.

## Assets

- Logo: the RayNet logo from `RayNux/assets/logo/Logo.svg`.
- Wallpapers: Raynux wallpapers from `RayNux/assets/`, converted to WebP. The RayNet logo and Raynux wallpapers are RayNet artwork.
- Font: [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk) (SIL Open Font License, see `assets/fonts/OFL.txt`), self-hosted.

## License

The website code is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): you can reuse and adapt it for non-commercial purposes if you credit RayNet. The RayNet logo and Raynux wallpapers are not covered and stay all rights reserved; the font is under the SIL Open Font License. See [`LICENSE`](LICENSE) for details.
