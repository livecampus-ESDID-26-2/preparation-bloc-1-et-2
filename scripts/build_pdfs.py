#!/usr/bin/env python3
"""
Génère le pack de PDF de révision (A4) dans pdf/ à partir des fichiers Markdown.
Usage : /usr/local/bin/python3 scripts/build_pdfs.py
"""

from __future__ import annotations

import base64
import html
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "pdf"
VENDOR_DIR = ROOT / "scripts" / ".vendor"

if VENDOR_DIR.is_dir():
    sys.path.insert(0, str(VENDOR_DIR))

import markdown  # noqa: E402
import fitz  # noqa: E402

CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

BUNDLES = [
    {
        "out": "00-Guide-RNCP37173-Blocs-1-et-2.pdf",
        "tag": "CADRAGE OFFICIEL · RNCP37173",
        "title": "Guide du titre RNCP37173",
        "subtitle": "Expert en sécurité des développements informatiques — Blocs BC01 & BC02",
        "accent": "#1e3a8a",
        "accent_soft": "#eff6ff",
        "files": [
            "00-titre-rncp-et-blocs-1-2.md",
        ],
    },
    {
        "out": "01-Pack-Revision-BC01-Audit-EBIOS-CSPN.pdf",
        "tag": "PACK DE RÉVISION · BLOC 1 (C1 → C5)",
        "title": "BC01 — Auditer la sécurité des applications",
        "subtitle": "EBIOS Risk Manager (5 ateliers), Plan d'audit, Analyse de risques, Rapport, Plan d'action & Certification CSPN",
        "accent": "#0f4c81",
        "accent_soft": "#f0f7ff",
        "files": [
            "01-fiches-BC01/00-synthese-ebios-rm.md",
            "01-fiches-BC01/01-C1-plan-d-audit.md",
            "01-fiches-BC01/02-C2-analyse-securite-et-risques.md",
            "01-fiches-BC01/03-C3-rapport-d-audit-et-ecarts.md",
            "01-fiches-BC01/04-C4-plan-d-action-remediation.md",
            "01-fiches-BC01/05-C5-preparation-certification-cspn.md",
        ],
    },
    {
        "out": "02-Pack-Revision-BC02-Politique-Formation-RGAA.pdf",
        "tag": "PACK DE RÉVISION · BLOC 2 (C6 → C11)",
        "title": "BC02 — Politique de sécurisation des applications",
        "subtitle": "PSSI applicative, Référentiel Développeur Sécurité, Veille, Compétences, Formation Security by Design & RGAA",
        "accent": "#065f46",
        "accent_soft": "#ecfdf5",
        "files": [
            "02-fiches-BC02/01-C6-politique-securite-applicative.md",
            "02-fiches-BC02/02-C7-referentiel-developpeur-securite.md",
            "02-fiches-BC02/03-C8-veille-technique-reglementaire.md",
            "02-fiches-BC02/04-C9-analyse-competences-equipes.md",
            "02-fiches-BC02/05-C10-plan-formation-sensibilisation.md",
            "02-fiches-BC02/06-C11-accessibilite-rgaa.md",
        ],
    },
    {
        "out": "03-Cas-Pratiques-Blancs-BC01-et-BC02.pdf",
        "tag": "ENTRAÎNEMENT · CAS PRATIQUES COMPLETS",
        "title": "Cas pratiques blancs — BC01 & BC02",
        "subtitle": "Modèles complets de bout en bout (MedVault Sign) : Audit & CSPN (BC01) + Politique & Formation (BC02)",
        "accent": "#4c1d95",
        "accent_soft": "#f5f3ff",
        "files": [
            "03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md",
            "04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md",
        ],
    },
    {
        "out": "04-Questions-Jury-Soutenance-Checklists.pdf",
        "tag": "PRÉPARATION ORALE & CONTRÔLE FINAL",
        "title": "Questions jury, Soutenance & Check-lists",
        "subtitle": "Banque de questions probables, trame de slides (posture consultant) et grilles anti-oubli C1–C11",
        "accent": "#9a3412",
        "accent_soft": "#fff7ed",
        "files": [
            "05-questions-jury.md",
            "10-trame-soutenance.md",
            "08-checklists-rendu.md",
        ],
    },
    {
        "out": "05-Banque-References-et-Prompts-IA.pdf",
        "tag": "BOÎTE À OUTILS JOUR J",
        "title": "Banque de références exactes & Prompts IA",
        "subtitle": "OWASP Top 10, articles de loi et délais, ISO 27002, exemples code sécurisé et prompts calibrés RNCP37173",
        "accent": "#334155",
        "accent_soft": "#f8fafc",
        "files": [
            "09-banque-references.md",
            "07-prompts-ia.md",
        ],
    },
    {
        "out": "06-Lexique-Technique-Complet.pdf",
        "tag": "GLOSSAIRE DE RÉFÉRENCE · BC01 & BC02",
        "title": "Lexique technique complet",
        "subtitle": "Tous les mots techniques, acronymes, normes, lois, vulnérabilités et outils avec définitions et exemples",
        "accent": "#0e7490",
        "accent_soft": "#ecfeff",
        "files": [
            "11-lexique-technique.md",
        ],
    },
    {
        "out": "07-Cours-de-Reference-Complets.pdf",
        "tag": "COURS INTÉGRÉS · DOSSIER 100 % AUTONOME",
        "title": "Cours de référence complets",
        "subtitle": "Méthodologie d'Audit, EBIOS RM (MetalTech), Stratégie SI (Normes & PCA/PRA), Remédiation & Législation, Pratique DevSecOps/PHP/Pentest",
        "accent": "#1e293b",
        "accent_soft": "#f1f5f9",
        "files": [
            "12-cours-de-reference/01-methodologie-audit.md",
            "12-cours-de-reference/02-ebios-rm-metaltech.md",
            "12-cours-de-reference/03-strategie-si-normes-pca-pra.md",
            "12-cours-de-reference/04-remediation-et-legislation.md",
            "12-cours-de-reference/05-pratique-devsecops-php-pentest.md",
        ],
    },
]

CSS_TEMPLATE = """
@page {
  size: A4;
  margin: 18mm 16mm 20mm 16mm;
}

* { box-sizing: border-box; }

body {
  font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: 9.6pt;
  line-height: 1.52;
  color: #1e293b;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

/* Couverture compacte en haut de page 1 */
.cover {
  background: linear-gradient(135deg, var(--accent) 0%, #0f172a 100%);
  color: #ffffff;
  border-radius: 10px;
  padding: 22px 24px 20px 24px;
  margin-bottom: 18px;
}

.cover__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.cover__tag {
  font-size: 7.5pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  background: rgba(255, 255, 255, 0.16);
  padding: 4px 10px;
  border-radius: 999px;
}

.cover__logo {
  height: 26px;
  background: #ffffff;
  padding: 3px 8px;
  border-radius: 5px;
}

.cover__title {
  font-size: 20pt;
  font-weight: 800;
  line-height: 1.18;
  margin: 0 0 6px 0;
  color: #ffffff;
  border: none;
  padding: 0;
}

.cover__subtitle {
  font-size: 9.8pt;
  line-height: 1.4;
  color: rgba(255, 255, 255, 0.88);
  margin: 0 0 12px 0;
}

.cover__meta {
  font-size: 8pt;
  color: rgba(255, 255, 255, 0.78);
  border-top: 1px solid rgba(255, 255, 255, 0.2);
  padding-top: 8px;
  display: flex;
  justify-content: space-between;
}

/* Sommaire */
.toc {
  background: var(--accent-soft);
  border: 1px solid #cbd5e1;
  border-left: 4px solid var(--accent);
  border-radius: 6px;
  padding: 12px 16px;
  margin-bottom: 18px;
  break-inside: avoid;
}

.toc__title {
  font-size: 9pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent);
  margin: 0 0 8px 0;
}

.toc ol {
  margin: 0;
  padding-left: 18px;
}

.toc li {
  margin: 3px 0;
  font-size: 9.2pt;
  color: #0f172a;
}

/* Chapitres */
.chapter {
  margin-top: 4px;
}

.chapter--break {
  page-break-before: always;
}

h1 {
  font-size: 15.5pt;
  font-weight: 800;
  color: var(--accent);
  margin: 0 0 10px 0;
  padding-bottom: 6px;
  border-bottom: 2.5px solid var(--accent);
  break-after: avoid;
}

h2 {
  font-size: 12pt;
  font-weight: 700;
  color: #0f172a;
  background: var(--accent-soft);
  border-left: 4px solid var(--accent);
  padding: 5px 10px;
  border-radius: 0 5px 5px 0;
  margin: 16px 0 8px 0;
  break-after: avoid;
}

h3 {
  font-size: 10.4pt;
  font-weight: 700;
  color: var(--accent);
  margin: 13px 0 5px 0;
  break-after: avoid;
}

h4 {
  font-size: 9.6pt;
  font-weight: 700;
  color: #334155;
  margin: 10px 0 4px 0;
  break-after: avoid;
}

p {
  margin: 0 0 7px 0;
  text-align: left;
}

ul, ol {
  margin: 0 0 8px 0;
  padding-left: 18px;
}

li {
  margin: 2.5px 0;
}

li > strong:first-child {
  color: #0f172a;
}

hr {
  border: none;
  border-top: 1px solid #e2e8f0;
  margin: 12px 0;
}

/* Encadrés (blockquotes) */
blockquote {
  margin: 8px 0 10px 0;
  padding: 8px 12px;
  background: #f8fafc;
  border-left: 3.5px solid var(--accent);
  border-radius: 0 5px 5px 0;
  color: #334155;
  font-size: 9.1pt;
  break-inside: avoid;
}

blockquote p:last-child {
  margin-bottom: 0;
}

/* Tableaux */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 8px 0 12px 0;
  font-size: 8.6pt;
  line-height: 1.4;
}

thead {
  display: table-header-group;
}

tr {
  break-inside: avoid;
}

th {
  background: var(--accent);
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 6px 8px;
  border: 1px solid var(--accent);
}

td {
  padding: 5.5px 8px;
  border: 1px solid #cbd5e1;
  vertical-align: top;
}

tbody tr:nth-child(even) {
  background: #f8fafc;
}

/* Code */
code {
  font-family: "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
  font-size: 8.4pt;
  background: #f1f5f9;
  color: #0f172a;
  padding: 1px 4px;
  border-radius: 3px;
}

pre {
  background: #0f172a;
  color: #e2e8f0;
  padding: 10px 12px;
  border-radius: 6px;
  overflow-x: auto;
  white-space: pre-wrap;
  word-wrap: break-word;
  font-size: 8.2pt;
  line-height: 1.42;
  margin: 8px 0 12px 0;
  break-inside: avoid;
}

pre code {
  background: transparent;
  color: inherit;
  padding: 0;
  font-size: inherit;
}

/* Diagramme Mermaid simplifié */
.mermaid-box {
  background: var(--accent-soft);
  border: 1px dashed var(--accent);
  border-radius: 6px;
  padding: 10px 12px;
  margin: 8px 0 12px 0;
  font-size: 8.6pt;
  color: #0f172a;
  break-inside: avoid;
}

.mermaid-box__label {
  font-size: 7.5pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent);
  margin-bottom: 4px;
}

a {
  color: var(--accent);
  text-decoration: none;
}

.chk {
  display: inline-block;
  width: 11px;
  height: 11px;
  border: 1.3px solid var(--accent);
  border-radius: 2px;
  margin-right: 5px;
  vertical-align: -1px;
}
"""


def clean_mermaid(md_text: str) -> str:
    """Remplace les blocs mermaid par une synthèse textuelle lisible hors ligne."""
    def repl(match: re.Match[str]) -> str:
        raw = match.group(1)
        nodes = dict(re.findall(r'([A-Za-z0-9_]+)\["([^"]+)"\]', raw))
        edges = re.findall(r'([A-Za-z0-9_]+)\s*-->\s*([A-Za-z0-9_]+)', raw)
        lines = []
        for src, dst in edges:
            s = nodes.get(src, src).replace("<br/>", " — ")
            d = nodes.get(dst, dst).replace("<br/>", " — ")
            lines.append(f"• {html.escape(s)}  ➜  {html.escape(d)}")
        body = "<br/>".join(lines) if lines else html.escape(raw.strip())
        return f'<div class="mermaid-box"><div class="mermaid-box__label">Schéma de flux</div>{body}</div>'

    return re.sub(r"```mermaid\s*\n(.*?)```", repl, md_text, flags=re.S)


def render_md(md_text: str) -> str:
    text = clean_mermaid(md_text)
    html_out = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists"],
    )
    # Checkboxes Markdown [ ] -> case visuelle
    html_out = re.sub(r"<li>\s*\[\s\]\s*", '<li><span class="chk"></span>', html_out)
    html_out = re.sub(r"<li>\s*\[[xX]\]\s*", '<li><span class="chk">✓</span>', html_out)
    return html_out


def extract_h1(md_text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md_text, flags=re.MULTILINE)
    return m.group(1).strip() if m else fallback


def add_page_numbers(pdf_path: Path, footer_left: str) -> int:
    doc = fitz.open(pdf_path)
    total = len(doc)
    for idx, page in enumerate(doc, start=1):
        w, h = page.rect.width, page.rect.height
        y_line = h - 32
        y_text = h - 20
        page.draw_line(fitz.Point(45, y_line), fitz.Point(w - 45, y_line), color=(0.82, 0.85, 0.90), width=0.6)
        page.insert_text(
            fitz.Point(45, y_text),
            footer_left,
            fontsize=7.8,
            fontname="helv",
            color=(0.42, 0.48, 0.56),
        )
        right_txt = f"Page {idx} / {total}"
        tw = fitz.get_text_length(right_txt, fontname="helv", fontsize=7.8)
        page.insert_text(
            fitz.Point(w - 45 - tw, y_text),
            right_txt,
            fontsize=7.8,
            fontname="helv",
            color=(0.42, 0.48, 0.56),
        )
    tmp_out = pdf_path.with_suffix(".tmp.pdf")
    doc.save(tmp_out, deflate=True, garbage=3)
    doc.close()
    tmp_out.replace(pdf_path)
    return total


def build_bundle(bundle: dict) -> None:
    sections_html = []
    toc_items = []
    files = bundle["files"]

    for i, rel in enumerate(files):
        p = ROOT / rel
        md_text = p.read_text(encoding="utf-8")
        h1 = extract_h1(md_text, p.stem)
        toc_items.append(h1)
        body_html = render_md(md_text)
        cls = "chapter chapter--break" if i > 0 else "chapter"
        sections_html.append(f'<section class="{cls}">{body_html}</section>')

    toc_html = ""
    if len(files) > 1:
        items = "".join(f"<li>{html.escape(t)}</li>" for t in toc_items)
        toc_html = f'<div class="toc"><div class="toc__title">Sommaire du livret</div><ol>{items}</ol></div>'

    today = date.today().strftime("%d/%m/%Y")

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>{html.escape(bundle["title"])}</title>
  <style>
    :root {{
      --accent: {bundle["accent"]};
      --accent-soft: {bundle["accent_soft"]};
    }}
    {CSS_TEMPLATE}
  </style>
</head>
<body>
  <header class="cover">
    <div class="cover__top">
      <span class="cover__tag">{html.escape(bundle["tag"])}</span>
    </div>
    <div class="cover__title">{html.escape(bundle["title"])}</div>
    <p class="cover__subtitle">{html.escape(bundle["subtitle"])}</p>
    <div class="cover__meta">
      <span>ESDI — Titre RNCP37173 (BC01 &amp; BC02)</span>
      <span>Généré le {today}</span>
    </div>
  </header>
  {toc_html}
  {"".join(sections_html)}
</body>
</html>
"""

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    out_pdf = PDF_DIR / bundle["out"]

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(full_html)
        html_path = Path(tf.name)

    try:
        cmd = [
            str(CHROME),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_pdf}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    finally:
        html_path.unlink(missing_ok=True)

    pages = add_page_numbers(out_pdf, f"RNCP37173 · {bundle['title']}")
    size_kb = out_pdf.stat().st_size // 1024
    print(f"✓ {bundle['out']} ({pages} pages, {size_kb} Ko)")


def main() -> int:
    if not CHROME.is_file():
        print(f"Erreur : Google Chrome introuvable ({CHROME})", file=sys.stderr)
        return 1
    for bundle in BUNDLES:
        build_bundle(bundle)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
