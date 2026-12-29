# Engagement invitation

One-page invitation for Hitheshvar & Abbiraami, in English and Tamil. Plain HTML, CSS and JS: no framework, dependencies, build step or tests.

## Run and deploy

```bash
python3 -m http.server 8000   # from the repo root, then open http://localhost:8000
```

- The local server ignores `vercel.json`, so the family paths give 404. Use query strings instead: `/?from=bride`, `/?from=groom`, and add `&lang=ta` for Tamil.
- Vercel deploys on push: each pull request gets a preview, and merging to `main` updates the live site (https://hithu-abbi.vercel.app).
- Every file in the repo root is publicly served. List anything that is not part of the site in `.vercelignore`.

## Files

- `index.html`: the whole site. Styles first, then markup, then five inline scripts in this order: scroll story, countdown/blessings/music, family versions, language switch, calendar menu.
- `vercel.json`: rewrites that send the family paths to `index.html`.
- `engagement.ics`: calendar download. `og-image.jpg`: WhatsApp link preview.
- `murugan.webp`, `music.m4a`, `favicon.svg`: opening picture, song (off until tapped), tab icon.

## Page versions

| Version | Paths | Local |
|---|---|---|
| Couple | `/` | `/` |
| Bride's parents | `/abbiraami`, `/engagement/abbi` | `/?from=bride` |
| Groom's parents | `/hitheshvar`, `/engagement/hithu` | `/?from=groom` |

- The misspelling `/engagment/...` works on purpose. Families may already have any of these links, so do not remove a path.
- A new path needs a rewrite in `vercel.json` (with and without the trailing slash) and must match the `side` regexes in the family script.
- Asset URLs must start with `/`, or they break on the nested paths.

## Text and languages

- The element holds the English and its `data-ta` attribute holds the Tamil. Change both together. HTML inside `data-ta` must be escaped (`&lt;small&gt;`).
- Text set from JS is not in `data-ta`: use the `TA` / `EN` tables through `L(key)`.
- The family script overwrites some text (`mantra`, `t3b`, `invp`, `signoff`) and, for the bride's side, swaps the name order. A wording change may be needed in its `T` table as well as the markup.
- The family script must run before the language script, which saves the English text when it starts.
- Each language mode shows only that language. The deity blessing lines (`#invoc`) are Tamil only and hidden in English by CSS.
- Tamil needs its own sizes and line heights: see the `html[lang=ta]` rules.
- Do not re-transliterate or "correct" names unless Hithesh asks. Several were fixed at the family's request. Initials stay in English letters.

## Scroll story

- `#stage` is a fixed 540x960 canvas scaled by `fit()`. Position things in those units.
- `A()` and `fade()` register animations that scrolling scrubs through `seek()`. Animations with `it: Infinity` play on their own.
- `A()` subtracts 2000 ms from any start of 6000 or more. Start times and section comments use the times before that shift; `END` (32000) and the ring box auto-open (24600) use the times after it.
- The intro plays by itself for `INTRO` (3600 ms), and scrolling drives the rest.
- Keep `prefers-reduced-motion` working when adding motion.

## Changing the date, time or venue

It is repeated in: the meta and `og:` tags, the `#stage` label, the story date and finale, the line under the invitation text, both detail cards, the footer, the countdown target, the Google and Outlook links, `engagement.ics` (UTC) and the `og-image.jpg` picture. Search for the old value in English, Tamil and UTC. When `og-image.jpg` changes, raise its `?v=` number so that WhatsApp fetches the new one.

## Design choices to keep

- One cream and gold South Indian Tamil theme throughout, with no dark scenes.
- The opening shows Lord Murugan, not Ganesha.
- Motion follows the scroll. Do not replace it with a video.
- Blessing line: "With the blessings of our families", not "elders".

## Check before opening a pull request

View all three versions in both languages at phone width (390x844). Scroll to the end, open the ring box, and look for Tamil text that is cut off or overlapping.
