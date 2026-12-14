#!/usr/bin/env python3
"""
Génère un PowerPoint à partir des fichiers Markdown d'un bloc (1 slide = 1 .md).

Usage :
    python generate_pptx.py bloc-1
    python generate_pptx.py bloc-2
    python generate_pptx.py bloc-1 -o output/perso.pptx

Sortie par défaut : output/soutenance-<bloc>.pptx

Convention Markdown (fichier dans <bloc>/slides/) :
    ---
    type: title          # optionnel : title | content (défaut)
    footer: Message clé  # optionnel
    ---

    # Titre de la slide

    - Point 1
    - Point 2

    Pour type: title, les lignes sous le titre deviennent le sous-titre.
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent

NAVY = RGBColor(0x0F, 0x2C, 0x59)
ACCENT = RGBColor(0x1B, 0x6C, 0xA8)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x4A, 0x4A, 0x4A)


@dataclass
class SlideDoc:
    path: Path
    title: str = ""
    bullets: list[str] = field(default_factory=list)
    subtitle_lines: list[str] = field(default_factory=list)
    footer: str = ""
    slide_type: str = "content"  # title | content


def _set_run(run, text: str, size: int, bold: bool = False, color: RGBColor = DARK) -> None:
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Calibri"


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, str] = {}
    for line in parts[1].strip().splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip().lower()] = value.strip()
    return meta, parts[2].lstrip("\n")


def parse_markdown(path: Path) -> SlideDoc:
    raw = path.read_text(encoding="utf-8")
    meta, body = parse_front_matter(raw)
    doc = SlideDoc(
        path=path,
        slide_type=meta.get("type", "content").lower(),
        footer=meta.get("footer", ""),
    )

    title_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    if title_match:
        doc.title = title_match.group(1).strip()
        body_after = body[title_match.end() :]
    else:
        body_after = body
        doc.title = path.stem

    bullets: list[str] = []
    subtitle: list[str] = []
    for line in body_after.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(">"):
            # footer alternatif si non défini en front matter
            note = stripped.lstrip("> ").strip()
            if note and not doc.footer:
                doc.footer = note
            continue
        if re.match(r"^[-*+]\s+", stripped):
            bullets.append(re.sub(r"^[-*+]\s+", "", stripped))
            continue
        if re.match(r"^\d+\.\s+", stripped):
            bullets.append(re.sub(r"^\d+\.\s+", "", stripped))
            continue
        # lignes normales → sous-titre (slide titre) ou bullet implicite
        subtitle.append(stripped)

    doc.bullets = bullets
    doc.subtitle_lines = subtitle
    return doc


def load_slides(slides_dir: Path) -> list[SlideDoc]:
    files = sorted(slides_dir.glob("*.md"))
    if not files:
        raise SystemExit(f"Aucun fichier .md dans {slides_dir}")
    return [parse_markdown(p) for p in files]


def add_title_slide(prs: Presentation, doc: SlideDoc) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), prs.slide_width, Inches(0.18))
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()

    box = slide.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(12), Inches(1.8))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(doc.title.split("\n")):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        _set_run(para.add_run(), line, 32, bold=True, color=NAVY)

    lines = doc.subtitle_lines or doc.bullets
    if lines:
        sub = slide.shapes.add_textbox(Inches(0.7), Inches(4.0), Inches(12), Inches(2.0))
        stf = sub.text_frame
        stf.word_wrap = True
        for i, line in enumerate(lines):
            para = stf.paragraphs[0] if i == 0 else stf.add_paragraph()
            _set_run(para.add_run(), line, 16, color=MUTED)


def add_content_slide(prs: Presentation, doc: SlideDoc) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.18), prs.slide_height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()

    tbox = slide.shapes.add_textbox(Inches(0.55), Inches(0.35), Inches(12.2), Inches(0.7))
    _set_run(tbox.text_frame.paragraphs[0].add_run(), doc.title, 24, bold=True, color=NAVY)

    line = slide.shapes.add_shape(1, Inches(0.55), Inches(1.05), Inches(4.5), Inches(0.04))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()

    items = doc.bullets or doc.subtitle_lines
    bbox = slide.shapes.add_textbox(Inches(0.7), Inches(1.35), Inches(12), Inches(5.2))
    tf = bbox.text_frame
    tf.word_wrap = True
    if not items:
        _set_run(tf.paragraphs[0].add_run(), "•  [À compléter]", 16, color=MUTED)
    else:
        for i, item in enumerate(items):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.space_after = Pt(10)
            _set_run(para.add_run(), f"•  {item}", 16, color=DARK)

    if doc.footer:
        fbox = slide.shapes.add_textbox(Inches(0.7), Inches(6.9), Inches(12), Inches(0.35))
        _set_run(fbox.text_frame.paragraphs[0].add_run(), doc.footer, 11, color=MUTED)


def build(bloc: str, output: Path | None = None) -> Path:
    bloc_dir = ROOT / bloc
    slides_dir = bloc_dir / "slides"
    if not slides_dir.is_dir():
        raise SystemExit(f"Dossier introuvable : {slides_dir}")

    docs = load_slides(slides_dir)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    for doc in docs:
        if doc.slide_type == "title":
            add_title_slide(prs, doc)
        else:
            add_content_slide(prs, doc)

    out_dir = ROOT / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = output or (out_dir / f"soutenance-{bloc}.pptx")
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(out)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère un PPTX depuis les Markdown d'un bloc.")
    parser.add_argument("bloc", choices=["bloc-1", "bloc-2"], help="Bloc à exporter")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Chemin du fichier .pptx (défaut : output/soutenance-<bloc>.pptx)",
    )
    args = parser.parse_args()

    path = build(args.bloc, args.output)
    print(f"OK — {path}")
    print(f"Slides lues depuis : {ROOT / args.bloc / 'slides'}")
    print("Import Google Slides : Fichier → Importer des diapositives → charger le .pptx")


if __name__ == "__main__":
    main()
