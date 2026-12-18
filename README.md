# NAEI — Free Monthly Edition archive

Public archive of the free monthly edition of [North Africa Energy Intelligence](https://www.northafricaenergy.com/).

- `NAEI-Free-Monthly-Edition.pdf` — always the latest edition (stable link used on the homepage).
- `editions/YYYY-MM-DD.pdf` — every edition, kept unchanged.
- `editions.json` — the list of editions; `index.html` is rebuilt from it with `python3 tools/build_index.py`.

Each new month: add the dated PDF to `editions/`, add a line to `editions.json`, replace `NAEI-Free-Monthly-Edition.pdf` with the same file, and rebuild `index.html`.
