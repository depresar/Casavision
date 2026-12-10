# CASAVISION website — notes for Claude

Static website of CASAVISION, a creative atelier in Dubai. English only. Hosted on GitHub Pages
from the `main` branch at https://www.casavisiondesign.com (the `CNAME` file holds the domain).
The owner is not a developer: answer her in the language she writes in (usually Russian),
explain changes in plain words, and show her the result.

## How the site is built
- **Never edit the `.html` files by hand.** They are generated. All page text, links and project
  data live in `tools/build.py`. After any change run:
  ```
  python3 tools/build.py
  ```
  This rewrites `index.html`, `about.html`, the six project pages, `404.html` and the `ru/` redirects.
- Styles: `assets/css/site.css`. Behaviour: `assets/js/site.js` (no libraries, no build step).
- `build.py` adds `?v=<hash>` to the CSS/JS links, so browsers pick up changes right away.

## Where things are in `tools/build.py`
| What | Where |
|---|---|
| Phone, email, Instagram, LinkedIn, WhatsApp links | constants at the top: `PHONE`, `EMAIL`, `IG`, `LI`, `WA`, `WA_NUMBER` |
| Contact form → WhatsApp number | `WA_NUMBER` (digits only, with country code). The form opens `wa.me/<number>?text=…` with the filled-in fields |
| Services block | `SERVICES` (name, one line, project slugs for "Seen in", form project type) |
| "How we work" steps | `STEPS` |
| Form choices | `PROJECT_TYPES`, `BUDGETS` |
| Projects (cards + case pages) | list `P`: `slug`, `tag` (word in the box on the case page: Residential / Interior / Event / Pop-up), `key` (image folder), `name`, `line`, `brief`, `idea`, `result`, `card`, `hero`, `card_alt`, `gallery` |
| About page values | `BELIEFS` |
| Hero, section titles, form labels | inside `home()`, `about()`, `project()` |

### Adding or changing a project
1. Put photos in `assets/img/<key>/` as `.webp` (max ~2400px long side, quality ~82):
   `cwebp -q 82 -resize 2400 0 in.png -o out.webp` or ImageMagick `convert in.png -resize '2400x2400>' -quality 82 out.webp`.
2. Add/edit the entry in `P`. Gallery items are `(image_name_without_ext, alt_text, layout)`;
   layouts: `w-full`, `w-half-l` + `w-half-r` (a pair), `w-mid`.
   Special items: `("@video:<name>", alt, layout)` uses `assets/video/<name>.mp4` + `<name>-poster.jpg`;
   `("@svg:sensorial/diagram", …)` inlines the vector diagram.
3. Add a 1200×630 preview image `assets/og/<slug>.jpg`.
4. Run the build. Every image needs a meaningful `alt` (project name + what is in the photo).

### Videos
H.264 MP4, no sound, under ~5 MB, with a poster frame:
`ffmpeg -i in.mp4 -an -c:v libx264 -crf 22 -preset slow -pix_fmt yuv420p -movflags +faststart out.mp4`

### Sensorial Dive diagram
Vector redraw in `tools/diagram_sensorial.py` → writes `assets/img/sensorial/diagram.svg` (desktop)
and `diagram-m.html` (stacked phone version). Run it, then run the build.

## Design rules (keep them)
- Colours: espresso `#1c110c`, cream `#f1e9e0`, gold `#b39262`, blue `#8fa9d6`. Tokens are at the top of `site.css`.
- Fonts: Cormorant Garamond (headings), Raleway (text). Body text 16px, captions at least 13px.
- Buttons are square-cornered, no rounded corners anywhere.
- Content must always be visible: only a light reveal (16px + fade, 0.35s, once). No blur on text.
- Respect `prefers-reduced-motion`.
- Check the phone layout (390px wide) after every visual change; the page must never scroll sideways.

## Publishing
Commit to `main` and push. GitHub Pages redeploys in about a minute. Then open
https://www.casavisiondesign.com and hard-refresh (Cmd+Shift+R) to check.
