"""Rebuild index.html (the public archive page) from editions.json.

Run from the repository root:  python3 tools/build_index.py
Newest edition first. The latest edition is also served at NAEI-Free-Monthly-Edition.pdf.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
editions = sorted(json.loads((ROOT / "editions.json").read_text()), key=lambda e: e["date"], reverse=True)
latest = editions[0]

rows = "\n".join(
    f'<li><a href="{html.escape(e["file"])}"><span>{html.escape(e["label"])}</span>'
    f'<span class="tag">{"Latest · " if e is latest else ""}PDF</span></a></li>'
    for e in editions
)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NAEI — Free Monthly Edition archive</title>
<meta name="description" content="Every free monthly edition of North Africa Energy Intelligence, as a PDF.">
<style>
  body {{ margin: 0; background: #070B12; color: #E8EDF5; font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif; line-height: 1.6; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 72px 24px 96px; }}
  .brand {{ font-family: ui-monospace, "JetBrains Mono", monospace; font-size: 13px; letter-spacing: .1em; text-transform: uppercase; color: #3DE0D0; margin: 0 0 16px; }}
  h1 {{ font-size: clamp(34px, 6vw, 52px); line-height: 1.05; letter-spacing: -.03em; margin: 0 0 16px; color: #FFB020; }}
  p {{ color: #B7C3D6; margin: 0 0 12px; }}
  .latest {{ display: inline-block; margin: 20px 0 48px; background: #FFB020; color: #1A1204; text-decoration: none; font-weight: 600; padding: 14px 22px; border-radius: 10px; }}
  h2 {{ font-size: 22px; margin: 0 0 12px; color: #E8EDF5; }}
  ul {{ list-style: none; padding: 0; margin: 0; border-top: 1px solid #1F2D44; }}
  li a {{ display: flex; justify-content: space-between; gap: 16px; padding: 18px 4px; border-bottom: 1px solid #1F2D44; color: #E8EDF5; text-decoration: none; font-weight: 500; }}
  li a:hover {{ color: #FFB020; }}
  .tag {{ font-family: ui-monospace, monospace; font-size: 13px; color: #3DE0D0; }}
  footer {{ margin-top: 48px; font-size: 13px; color: #93A1B8; }}
  footer a {{ color: #FFB020; }}
</style>
</head>
<body>
<main>
<p class="brand">North Africa Energy Intelligence</p>
<h1>Free Monthly Edition archive</h1>
<p>Every free monthly edition, as a PDF: upstream opportunities across Algeria, Libya, Egypt, Tunisia, Morocco, Mauritania and Niger, ranked out of 100, with a source for every item.</p>
<a class="latest" href="NAEI-Free-Monthly-Edition.pdf">↓ Latest edition — {html.escape(latest["label"])}</a>
<h2>All editions</h2>
<ul>
{rows}
</ul>
<footer>Each edition reflects the facts on its date and is not updated afterwards. <a href="https://www.northafricaenergy.com/">northafricaenergy.com</a> · <a href="https://www.northafricaenergy.com/naeipro">NAEI Pro</a></footer>
</main>
</body>
</html>
"""
(ROOT / "index.html").write_text(page)
print(f"index.html: {len(editions)} edition(s), latest {latest['label']}")
