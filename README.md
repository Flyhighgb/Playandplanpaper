# playandplanpaper.com

Free printable makers (calendar, bingo, chore/reward charts, treasure hunts, quiz sheets) plus guides.

Build: `python3 _build/v2/site.py` from the repo root, then commit. Cloudflare Pages serves the repo root as-is.

- `_build/v2/site.py` – page generator (SEO, schema, sitemap, redirects, llms.txt)
- `_build/v2/app.js`, `site.css` – the makers and design (copied to /assets/)
- `_build/v2/data.py` – bingo themes and chore lists
- `_build/guides*.py`, `hunts_data.py` – guide content and clue banks
- `_build/build.py` is the old shop build; don't run it.
