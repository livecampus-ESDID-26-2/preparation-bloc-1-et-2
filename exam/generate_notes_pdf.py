#!/usr/bin/env python3
"""
Convertit les notes de révision Markdown en PDF lisible.

Usage :
    python generate_notes_pdf.py                 # bloc-1 + bloc-2 si présents
    python generate_notes_pdf.py bloc-1
    python generate_notes_pdf.py path/to/notes.md
"""

from __future__ import annotations

import argparse
import re
import sys
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"

# Vendor local (markdown, xhtml2pdf, …)
VENDOR = ROOT / ".vendor"
if VENDOR.is_dir():
    sys.path.insert(0, str(VENDOR))

import markdown
from xhtml2pdf import pisa


ASSETS = ROOT / "assets"
LOGO_PDF = ASSETS / "logo-livecampus-transparent.png"
if not LOGO_PDF.is_file():
    LOGO_PDF = ASSETS / "logo-livecampus.png"

CSS = """
@page {
  size: A4;
  margin: 2.4cm 1.6cm 2.2cm 1.6cm;
  @frame header {
    -pdf-frame-content: headerContent;
    top: 0.4cm;
    margin-left: 1.6cm;
    margin-right: 1.6cm;
    height: 1.6cm;
  }
  @frame footer {
    -pdf-frame-content: footerContent;
    bottom: 0.6cm;
    margin-left: 1.6cm;
    margin-right: 1.6cm;
    height: 1.2cm;
  }
}

body {
  font-family: Helvetica, Arial, sans-serif;
  font-size: 10.5pt;
  line-height: 1.45;
  color: #1a1a1a;
}

h1 {
  font-size: 20pt;
  color: #0F2C59;
  border-bottom: 3pt solid #1B6CA8;
  padding-bottom: 6pt;
  margin-top: 0;
  margin-bottom: 14pt;
}

h2 {
  font-size: 13.5pt;
  color: #0F2C59;
  margin-top: 18pt;
  margin-bottom: 8pt;
  border-bottom: 1pt solid #E8F0FB;
  padding-bottom: 4pt;
  page-break-after: avoid;
}

h3 {
  font-size: 11.5pt;
  color: #1B6CA8;
  margin-top: 12pt;
  margin-bottom: 6pt;
  page-break-after: avoid;
}

h4 {
  font-size: 10.5pt;
  color: #0F2C59;
  margin-top: 10pt;
  margin-bottom: 4pt;
}

p { margin: 0 0 8pt 0; }

blockquote {
  background-color: #E8F0FB;
  border-left: 3pt solid #1B6CA8;
  margin: 10pt 0;
  padding: 8pt 10pt;
  color: #2a2a2a;
}

ul, ol {
  margin: 4pt 0 10pt 16pt;
  padding: 0;
}

li { margin-bottom: 3pt; }

code {
  font-family: Courier, monospace;
  font-size: 8.5pt;
  background-color: #F4F6F8;
  color: #0F2C59;
}

pre {
  background-color: #F4F6F8;
  border: 0.5pt solid #D0D7DE;
  padding: 8pt;
  font-size: 8pt;
  line-height: 1.35;
  white-space: pre-wrap;
}

a {
  color: #1B6CA8;
  text-decoration: underline;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 8pt 0 14pt 0;
  font-size: 9pt;
  page-break-inside: avoid;
}

th {
  background-color: #0F2C59;
  color: #ffffff;
  font-weight: bold;
  text-align: left;
  padding: 5pt 6pt;
  border: 0.5pt solid #0F2C59;
}

td {
  padding: 4pt 6pt;
  border: 0.5pt solid #C5D0DC;
  vertical-align: top;
}

tr:nth-child(even) td {
  background-color: #F5F8FC;
}

hr {
  border: none;
  border-top: 0.5pt solid #C5D0DC;
  margin: 14pt 0;
}

.cover-meta {
  color: #4A4A4A;
  font-size: 10pt;
  margin-bottom: 16pt;
}

#headerContent {
  border-bottom: 0.5pt solid #C5D0DC;
  padding-bottom: 4pt;
}

#headerContent table {
  width: 100%;
  border: none;
  margin: 0;
}

#headerContent td {
  border: none;
  padding: 0;
  vertical-align: middle;
  background-color: #ffffff;
}

#headerContent .brand {
  font-size: 9pt;
  color: #0F2C59;
  text-align: right;
}

#footerContent {
  font-size: 8pt;
  color: #6A6A6A;
  text-align: center;
  border-top: 0.5pt solid #C5D0DC;
  padding-top: 4pt;
}
"""


def _sanitize_for_pdf(text: str) -> str:
    """Remplace glyphes absents de Helvetica (xhtml2pdf) par des equivalents ASCII."""
    repl = {
        "→": "->",
        "←": "<-",
        "↔": "<->",
        "≠": "!=",
        "≥": ">=",
        "≤": "<=",
        "≈": "~",
        "×": "x",
        "·": "-",
        "•": "-",
        "–": "-",
        "—": "-",
        "…": "...",
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        " ": " ",  # narrow no-break space
        " ": " ",  # nbsp
        "ᵉ": "e",
        "✅": "[OK]",
        "❌": "[NON]",
        "📖": "",
        "🎤": "",
        "🏛️": "",
        "🔬": "",
        "⚠️": "",
        "🛡️": "",
        "🔧": "",
        "📐": "",
        "«": '"',
        "»": '"',
    }
    for src, dst in repl.items():
        text = text.replace(src, dst)
    # Autres emoji / symboles hors BMP basique -> retire
    text = re.sub(r"[\U00010000-\U0010ffff]", "", text)
    return text


def md_to_html(md_text: str, title: str) -> str:
    md_text = _sanitize_for_pdf(md_text)

    body = markdown.markdown(
        md_text,
        extensions=[
            "tables",
            "fenced_code",
            "sane_lists",
            "nl2br",
            "smarty",
        ],
        output_format="html5",
    )
    # Autolink bare URLs remaining in HTML text nodes (simple pass)
    body = re.sub(
        r'(?<!["\'>])(https?://[^\s<]+)',
        r'<a href="\1">\1</a>',
        body,
    )

    logo_tag = ""
    if LOGO_PDF.is_file():
        # chemin file:// pour xhtml2pdf
        logo_uri = LOGO_PDF.resolve().as_uri()
        logo_tag = f'<img src="{logo_uri}" height="42" />'

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <style>{CSS}</style>
</head>
<body>
  <div id="headerContent">
    <table><tr>
      <td style="width:55px;">{logo_tag}</td>
      <td class="brand">LiveCampus · MASIA Antoine · RNCP37173</td>
    </tr></table>
  </div>
  <div class="cover-meta">Notes de revision orale — document d'exam</div>
  {body}
  <div id="footerContent">
    LiveCampus · {title} — page <pdf:pagenumber/> / <pdf:pagecount/>
  </div>
</body>
</html>
"""


def write_pdf_from_markdown(md_path: Path, pdf_path: Path | None = None) -> Path:
    if not md_path.is_file():
        raise FileNotFoundError(md_path)
    pdf_path = pdf_path or md_path.with_suffix(".pdf")
    title = md_path.stem.replace("-", " ")
    html = md_to_html(md_path.read_text(encoding="utf-8"), title=title)

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with open(pdf_path, "wb") as out:
        result = pisa.CreatePDF(src=BytesIO(html.encode("utf-8")), dest=out, encoding="utf-8")
    if result.err:
        raise RuntimeError(f"Échec génération PDF ({result.err}) : {md_path}")
    return pdf_path


def generate_for_bloc(bloc: str) -> Path:
    md = OUT / f"notes-revision-{bloc}.md"
    pdf = OUT / f"notes-revision-{bloc}.pdf"
    return write_pdf_from_markdown(md, pdf)


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère les PDF des notes de révision.")
    parser.add_argument(
        "cible",
        nargs="?",
        default="all",
        help="bloc-1 | bloc-2 | all | chemin.md",
    )
    args = parser.parse_args()

    targets: list[Path] = []
    if args.cible in ("all", "bloc-1", "bloc-2"):
        blocs = ["bloc-1", "bloc-2"] if args.cible == "all" else [args.cible]
        for b in blocs:
            p = OUT / f"notes-revision-{b}.md"
            if p.is_file():
                targets.append(p)
            else:
                print(f"SKIP — absent : {p}")
    else:
        targets.append(Path(args.cible))

    if not targets:
        raise SystemExit("Aucun fichier notes Markdown à convertir.")

    for md in targets:
        pdf = write_pdf_from_markdown(md)
        print(f"OK — {pdf} ({pdf.stat().st_size // 1024} Ko)")


if __name__ == "__main__":
    main()
