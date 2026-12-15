#!/usr/bin/env python3
"""
Génère un PowerPoint + une note de révision orale à partir des Markdown d'un bloc.

Usage :
    python generate_pptx.py bloc-1
    python generate_pptx.py bloc-2

Sorties (dossier output/) :
    MASIA-Antoine-soutenance-<bloc>.pptx
    notes-revision-<bloc>.md   ← détail à mentionner à l'oral, slide par slide

Convention Markdown (fichier dans <bloc>/slides/) :
    ---
    type: title          # optionnel : title | content (défaut)
    footer: Message clé  # optionnel -> encadré « À retenir »
    section: Partie 1    # optionnel -> surtitre au-dessus du titre
    ---

    # Titre de la slide

    - Point 1
    - Point 2

    ## Notes oral

    - Ce qu'il faut dire / nuancer devant le jury
    - Pièges à anticiper
"""

from __future__ import annotations

import argparse
import re
import zipfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent

NAVY = RGBColor(0x0F, 0x2C, 0x59)
ACCENT = RGBColor(0x1F, 0x6F, 0xD1)
DARK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x6B, 0x72, 0x80)
FONT = "Arial"

NOTES_HEADING_RE = re.compile(
    r"^##\s+Notes?\s+orale?s?\s*$",
    re.IGNORECASE | re.MULTILINE,
)


@dataclass
class SlideDoc:
    path: Path
    title: str = ""
    bullets: list[str] = field(default_factory=list)
    subtitle_lines: list[str] = field(default_factory=list)
    footer: str = ""
    section: str = ""  # surtitre (ex. « Partie 1 · Identification des menaces »)
    slide_type: str = "content"  # title | content
    oral_notes: list[str] = field(default_factory=list)
    # Chaque tableau = liste de lignes ; ligne 0 = en-têtes, suites = données
    tables: list[list[list[str]]] = field(default_factory=list)
    # Chemins absolus vers images Markdown ![alt](path)
    images: list[Path] = field(default_factory=list)


def _clean_md(text: str) -> str:
    """Retire le markdown inline non rendu (bold, italic) et normalise les fleches."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = text.replace("→", "->").replace("←", "<-")
    text = text.replace("`", "")
    return text


URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")


def _set_run(
    run,
    text: str,
    size: int,
    bold: bool = False,
    color: RGBColor = DARK,
    hyperlink: str | None = None,
) -> None:
    run.text = _clean_md(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = FONT
    if hyperlink:
        run.hyperlink.address = hyperlink
        # Soulignement typique des liens
        run.font.underline = True


def _add_text_with_links(para, text: str, size: int, color: RGBColor = DARK) -> None:
    """Ajoute du texte dans un paragraphe en rendant chaque URL cliquable."""
    text = _clean_md(text)
    pos = 0
    for match in URL_RE.finditer(text):
        if match.start() > pos:
            run = para.add_run()
            _set_run(run, text[pos : match.start()], size, color=color)
        raw = match.group(0)
        url = raw.rstrip(".,;)")
        run = para.add_run()
        _set_run(run, url, size, color=ACCENT, hyperlink=url)
        if len(raw) > len(url):
            run_t = para.add_run()
            _set_run(run_t, raw[len(url) :], size, color=color)
        pos = match.end()
    if pos < len(text):
        run = para.add_run()
        _set_run(run, text[pos:], size, color=color)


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


def split_oral_notes(body: str) -> tuple[str, list[str]]:
    match = NOTES_HEADING_RE.search(body)
    if not match:
        return body, []
    content = body[: match.start()].rstrip()
    notes_body = body[match.end() :].strip()
    notes: list[str] = []
    for line in notes_body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if re.match(r"^[-*+]\s+", stripped):
            notes.append(re.sub(r"^[-*+]\s+", "", stripped))
        elif re.match(r"^\d+\.\s+", stripped):
            notes.append(re.sub(r"^\d+\.\s+", "", stripped))
        else:
            notes.append(stripped)
    return content, notes


def parse_markdown(path: Path) -> SlideDoc:
    raw = path.read_text(encoding="utf-8")
    meta, body = parse_front_matter(raw)
    body, oral_notes = split_oral_notes(body)

    doc = SlideDoc(
        path=path,
        slide_type=meta.get("type", "content").lower(),
        footer=meta.get("footer", ""),
        section=meta.get("section", ""),
        oral_notes=oral_notes,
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
    tables: list[list[list[str]]] = []
    images: list[Path] = []
    current_table: list[list[str]] = []
    img_re = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

    def _flush_table() -> None:
        if current_table:
            tables.append(current_table[:])
            current_table.clear()

    def _resolve_image(ref: str) -> Path | None:
        candidate = Path(ref)
        if not candidate.is_absolute():
            # Relatif au fichier slide, puis au dossier contenu du bloc
            candidate = (path.parent / ref).resolve()
            if not candidate.is_file():
                candidate = (path.parent.parent / "contenu" / Path(ref).name).resolve()
        return candidate if candidate.is_file() else None

    for line in body_after.splitlines():
        stripped = line.strip()
        if not stripped:
            _flush_table()
            continue
        if stripped.startswith(">"):
            note = stripped.lstrip("> ").strip()
            if note and not doc.footer:
                doc.footer = note
            continue
        img_match = img_re.search(stripped)
        if img_match:
            resolved = _resolve_image(img_match.group(2).strip())
            if resolved:
                images.append(resolved)
            continue
        # Ligne de tableau Markdown
        if stripped.startswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            # Ignorer les lignes séparateurs (---|--- ou :---:)
            if all(re.match(r"^:?-+:?$", c) for c in cells if c):
                continue
            current_table.append(cells)
            continue
        _flush_table()
        if re.match(r"^[-*+]\s+", stripped):
            bullets.append(re.sub(r"^[-*+]\s+", "", stripped))
            continue
        if re.match(r"^\d+\.\s+", stripped):
            bullets.append(re.sub(r"^\d+\.\s+", "", stripped))
            continue
        subtitle.append(stripped)

    _flush_table()
    doc.bullets = bullets
    doc.subtitle_lines = subtitle
    doc.tables = tables
    doc.images = images
    return doc


def load_slides(slides_dir: Path) -> list[SlideDoc]:
    files = sorted(slides_dir.glob("*.md"))
    if not files:
        raise SystemExit(f"Aucun fichier .md dans {slides_dir}")
    return [parse_markdown(p) for p in files]


def _attach_notes(slide, doc: SlideDoc) -> None:
    if not doc.oral_notes:
        return
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = "\n".join(f"• {n}" for n in doc.oral_notes)


ASSETS = ROOT / "assets"
PHOTO_PATH = ASSETS / "antoine_masia.png"
SIGNATURE_PATH = ASSETS / "signature_antoine_masia.png"
LOGO_PATH = ASSETS / "logo-livecampus-transparent.png"
# Fallback si transparent indisponible
if not LOGO_PATH.is_file():
    LOGO_PATH = ASSETS / "logo-livecampus.png"


# ---------------------------------------------------------------------------
# Thème « cabinet de conseil » : géométrie, couleurs, mesure du texte
# ---------------------------------------------------------------------------

WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xE3, 0xE8, 0xEF)
PANEL = RGBColor(0xF4, 0xF7, 0xFB)
ACCENT_SOFT = RGBColor(0xE8, 0xF1, 0xFC)
SKY = RGBColor(0xA9, 0xCB, 0xF5)
NAVY_RING = RGBColor(0x1C, 0x3D, 0x6E)

SLIDE_W = 13.333
SLIDE_H = 7.5
MARGIN_X = 0.6
CONTENT_W = SLIDE_W - 2 * MARGIN_X
BODY_TOP = 1.7
BODY_BOTTOM = 6.8
FOOTER_LINE_Y = 7.0

LINE_SPACING = 1.2  # hauteur de ligne = 1.2 × taille de police
CELL_PAD_X = 0.08
CELL_PAD_Y = 0.045

_FONT_FILES = {
    False: "/System/Library/Fonts/Supplemental/Arial.ttf",
    True: "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
}


@lru_cache(maxsize=64)
def _pil_font(size_pt: float, bold: bool):
    try:
        from PIL import ImageFont

        return ImageFont.truetype(_FONT_FILES[bold], int(round(size_pt * 10)))
    except Exception:  # noqa: BLE001 — police absente : estimation
        return None


def _text_width(text: str, size_pt: float, bold: bool = False) -> float:
    """Largeur du texte en pouces (Arial)."""
    font = _pil_font(size_pt, bold)
    if font is None:
        return len(text) * size_pt * (0.56 if bold else 0.52) / 72
    return font.getlength(text) / 720


def _count_lines(segments: list[tuple[str, bool]], size_pt: float, width_in: float) -> int:
    """Nombre de lignes après retour à la ligne automatique (segments = (texte, gras))."""
    words: list[tuple[str, bool]] = []
    for text, bold in segments:
        for token in re.findall(r"\S+\s*", text):
            words.append((token, bold))
    width_in *= 0.97  # marge : le moteur de rendu (PowerPoint, Google Slides) coupe un peu plus tôt
    lines, current = 1, 0.0
    for token, bold in words:
        w = _text_width(token, size_pt, bold)
        w_trim = _text_width(token.rstrip(), size_pt, bold)
        if current > 0 and current + w_trim > width_in:
            lines += 1
            current = 0.0
        if w_trim > width_in:  # URL plus longue qu'une ligne : coupée n'importe où
            extra = int(w_trim // width_in)
            lines += extra
            current = w_trim - extra * width_in
        else:
            current += w
    return lines


def _line_h(size_pt: float) -> float:
    return size_pt * LINE_SPACING / 72


def _no_insets(tf) -> None:
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = True


def _rect(slide, x, y, w, h, color: RGBColor, *, rounded: bool = False, line: RGBColor | None = None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h),
    )
    if rounded:
        shape.adjustments[0] = 0.12
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(0.75)
    shape.shadow.inherit = False
    return shape


def _textbox(slide, x, y, w, h):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    _no_insets(box.text_frame)
    return box


def _letter_spacing(run, hundredths_pt: int) -> None:
    run._r.get_or_add_rPr().set("spc", str(hundredths_pt))


def _bulletize(para, color_hex: str, indent_in: float) -> None:
    """Puce carrée colorée avec retrait suspendu (rendu natif PowerPoint / Google Slides)."""
    pPr = para._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(indent_in))))
    pPr.set("indent", str(-int(Inches(indent_in))))
    bu_clr = etree.SubElement(pPr, qn("a:buClr"))
    etree.SubElement(bu_clr, qn("a:srgbClr")).set("val", color_hex)
    etree.SubElement(pPr, qn("a:buSzPct")).set("val", "70000")
    etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Arial")
    etree.SubElement(pPr, qn("a:buChar")).set("char", "■")


LABEL_RE = re.compile(r"^([^·=]{2,32}?)\s:\s(.+)$")


def _split_label(item: str) -> tuple[str | None, str]:
    """« Libellé : texte » -> (libellé, texte) quand le libellé est court."""
    text = _clean_md(item)
    m = LABEL_RE.match(text)
    if m and "http" not in m.group(1):
        return m.group(1).strip(), m.group(2).strip()
    return None, text


def _add_livecampus_logo(slide, x: float, y: float, height_in: float) -> None:
    if LOGO_PATH.is_file():
        slide.shapes.add_picture(str(LOGO_PATH), Inches(x), Inches(y), height=Inches(height_in))


# ---------------------------------------------------------------------------
# Slide titre
# ---------------------------------------------------------------------------

def add_title_slide(prs: Presentation, doc: SlideDoc) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    panel_w = 8.4

    _rect(slide, 0, 0, panel_w, SLIDE_H, NAVY)
    # Motif discret : deux cercles concentriques dans le coin bas du panneau
    for size, x, y in ((4.6, -1.6, 4.6), (3.2, -0.9, 5.3)):
        ring = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(size), Inches(size))
        ring.fill.background()
        ring.line.color.rgb = NAVY_RING
        ring.line.width = Pt(1.5)
        ring.shadow.inherit = False
    _rect(slide, panel_w, 0, 0.09, SLIDE_H, ACCENT)

    lines = [_clean_md(l) for l in (doc.subtitle_lines or doc.bullets)]
    kicker = next((l for l in lines if "RNCP" in l), "")
    name = next((l for l in lines if "MASIA" in l.upper()), "")
    subtitles = [l for l in lines if l not in (kicker, name) and not l.startswith("[")]

    x, w = 0.85, panel_w - 1.5
    y = 1.35
    if kicker:
        box = _textbox(slide, x, y, w, 0.3)
        run = box.text_frame.paragraphs[0].add_run()
        _set_run(run, kicker.upper(), 12, bold=True, color=SKY)
        _letter_spacing(run, 150)
        y += 0.55

    title_size = 36
    n_lines = _count_lines([(doc.title, True)], title_size, w)
    title_h = n_lines * _line_h(title_size)
    box = _textbox(slide, x, y, w, title_h)
    _set_run(box.text_frame.paragraphs[0].add_run(), doc.title, title_size, bold=True, color=WHITE)
    y += title_h + 0.3

    _rect(slide, x, y, 1.1, 0.06, ACCENT)
    y += 0.35

    for sub in subtitles:
        box = _textbox(slide, x, y, w, 0.4)
        _set_run(box.text_frame.paragraphs[0].add_run(), sub, 18, color=SKY)
        y += 0.45

    # Colonne droite : logo, photo en médaillon, nom, signature
    right_x = panel_w + 0.09
    right_w = SLIDE_W - right_x
    cx = right_x + right_w / 2
    _add_livecampus_logo(slide, SLIDE_W - 0.55 - 0.8, 0.45, 0.8)

    photo = 2.3
    py = 1.85
    if PHOTO_PATH.is_file():
        halo = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(cx - photo / 2 - 0.1), Inches(py - 0.1),
            Inches(photo + 0.2), Inches(photo + 0.2),
        )
        halo.fill.solid()
        halo.fill.fore_color.rgb = ACCENT_SOFT
        halo.line.fill.background()
        halo.shadow.inherit = False
        pic = slide.shapes.add_picture(
            str(PHOTO_PATH), Inches(cx - photo / 2), Inches(py), Inches(photo), Inches(photo)
        )
        pic.auto_shape_type = MSO_SHAPE.OVAL

    ny = py + photo + 0.35
    if name:
        box = _textbox(slide, right_x + 0.3, ny, right_w - 0.6, 0.4)
        para = box.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.CENTER
        _set_run(para.add_run(), name, 22, bold=True, color=NAVY)
        box = _textbox(slide, right_x + 0.3, ny + 0.45, right_w - 0.6, 0.3)
        para = box.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.CENTER
        _set_run(para.add_run(), "Candidat · Consultant cybersécurité", 12, color=MUTED)

    if SIGNATURE_PATH.is_file():
        sig_h = 0.62
        sig_w = sig_h * 706 / 172
        _rect(slide, cx - 1.2, ny + 1.05, 2.4, 0.015, LINE)
        slide.shapes.add_picture(
            str(SIGNATURE_PATH), Inches(cx - sig_w / 2), Inches(ny + 1.15), height=Inches(sig_h)
        )

    _attach_notes(slide, doc)


# ---------------------------------------------------------------------------
# Tableaux
# ---------------------------------------------------------------------------

# Code couleur CVSS 3.1 (NVD) : fond + texte
# Critique >= 9.0 | Elevee 7.0-8.9 | Moyenne 4.0-6.9 | Faible < 4.0
CVSS_COLORS = {
    "critique": ("B71C1C", WHITE),   # rouge
    "elevee": ("E65100", WHITE),     # orange
    "moyenne": ("F9A825", DARK),     # ambre
    "faible": ("2E7D32", WHITE),     # vert
}


def _cvss_severity(text: str) -> str | None:
    """Detecte un niveau de criticite CVSS 3.1 dans une cellule."""
    t = text.strip().lower()
    # Mots-cles explicites
    if "critique" in t or "critical" in t:
        return "critique"
    if "élev" in t or "elev" in t or "high" in t:
        return "elevee"
    if "moyenne" in t or "medium" in t:
        return "moyenne"
    if "faible" in t or "low" in t:
        return "faible"
    # Score numerique seul (ex. 9.8 ou 9,8)
    m = re.fullmatch(r"(\d+[.,]\d+)", t.replace(" ", ""))
    if m:
        score = float(m.group(1).replace(",", "."))
        if score >= 9.0:
            return "critique"
        if score >= 7.0:
            return "elevee"
        if score >= 4.0:
            return "moyenne"
        return "faible"
    return None


def _column_widths(table_data: list[list[str]], width_in: float, size_pt: float = 14) -> list[float]:
    n_cols = max(len(row) for row in table_data)
    longest = [
        max(len(_clean_md(row[ci])) if ci < len(row) else 0 for row in table_data)
        for ci in range(n_cols)
    ]
    weights = [min(max(n, 10), 60) for n in longest]
    # Un mot ne se coupe pas : chaque colonne doit contenir son mot le plus long.
    min_w = [
        max(
            (_text_width(word, size_pt + 1, True) for row in table_data if ci < len(row)
             for word in _clean_md(row[ci]).split()),
            default=0.0,
        ) / 0.97 + 2 * CELL_PAD_X + 0.05
        for ci in range(n_cols)
    ]
    fixed: dict[int, float] = {}
    while True:
        free = [ci for ci in range(n_cols) if ci not in fixed]
        rest = width_in - sum(fixed.values())
        total = sum(weights[ci] for ci in free) or 1
        widths = {ci: rest * weights[ci] / total for ci in free}
        too_small = [ci for ci in free if widths[ci] < min_w[ci]]
        if not too_small or len(too_small) == len(free):
            widths.update(fixed)
            return [widths[ci] for ci in range(n_cols)]
        for ci in too_small:
            fixed[ci] = min_w[ci]


def _row_heights(table_data: list[list[str]], widths: list[float], size_pt: float) -> list[float]:
    heights = []
    for ri, row in enumerate(table_data):
        size = size_pt + 1 if ri == 0 else size_pt
        lines = 1
        for ci, w in enumerate(widths):
            text = _clean_md(row[ci]) if ci < len(row) else ""
            lines = max(lines, _count_lines([(text, ri == 0)], size, w - 2 * CELL_PAD_X))
        heights.append(lines * _line_h(size) + 2 * CELL_PAD_Y + 0.04)
    return heights


def _table_height(table_data, width_in: float, size_pt: float) -> float:
    return sum(_row_heights(table_data, _column_widths(table_data, width_in, size_pt), size_pt))


def _cell_border(tcPr, color_hex: str, sides=("a:lnL", "a:lnR", "a:lnT", "a:lnB")) -> None:
    for tag in sides:
        ln = etree.SubElement(tcPr, qn(tag), w="9525", cap="flat", cmpd="sng", algn="ctr")
        fill = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(fill, qn("a:srgbClr")).set("val", color_hex)


def _render_table(slide, table_data: list[list[str]], x: float, y: float, width_in: float,
                  size_pt: float) -> float:
    """Tableau épuré : en-tête navy, lignes alternées, filets fins. Renvoie la hauteur."""
    if not table_data:
        return 0.0
    n_rows = len(table_data)
    n_cols = max(len(row) for row in table_data)
    widths = _column_widths(table_data, width_in, size_pt)
    heights = _row_heights(table_data, widths, size_pt)

    shape = slide.shapes.add_table(
        n_rows, n_cols, Inches(x), Inches(y), Inches(width_in), Inches(sum(heights))
    )
    tbl = shape.table
    tbl.horz_banding = False
    tbl.first_row = True
    emu_widths = [int(Inches(w)) for w in widths]
    emu_widths[-1] = int(Inches(width_in)) - sum(emu_widths[:-1])
    for ci, w in enumerate(emu_widths):
        tbl.columns[ci].width = w
    for ri, h in enumerate(heights):
        tbl.rows[ri].height = int(Inches(h))

    header = [_clean_md(c).lower() for c in table_data[0]]
    severity_cols = {
        i for i, h in enumerate(header)
        if any(k in h for k in ("cvss", "niveau", "critic", "sévérité", "severite"))
    }
    first_col_short = max(len(_clean_md(r[0])) for r in table_data[1:]) <= 12 if n_rows > 1 else False

    for ri, row in enumerate(table_data):
        is_header = ri == 0
        # Seules les colonnes CVSS / Niveau portent la couleur : un KPI comme
        # « 0 CVE critique » ne doit pas être lu comme un niveau de criticité.
        row_sev = None
        if not is_header:
            for ci in sorted(severity_cols):
                if ci < len(row):
                    row_sev = _cvss_severity(_clean_md(row[ci]))
                    if row_sev:
                        break

        for ci in range(n_cols):
            cell = tbl.cell(ri, ci)
            text = _clean_md(row[ci] if ci < len(row) else "")
            use_sev = None
            if not is_header and ci in severity_cols:
                use_sev = _cvss_severity(text) or row_sev

            cell.margin_left = cell.margin_right = Inches(CELL_PAD_X)
            cell.margin_top = cell.margin_bottom = Inches(CELL_PAD_Y)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE

            tcPr = cell._tc.get_or_add_tcPr()
            if is_header:
                bg, fg, bold = "0F2C59", WHITE, True
                _cell_border(tcPr, "0F2C59")
            elif use_sev:
                bg, fg = CVSS_COLORS[use_sev]
                bold = True
                _cell_border(tcPr, "FFFFFF")
            else:
                bg = "F4F7FB" if ri % 2 == 0 else "FFFFFF"
                bold = ci == 0 and first_col_short
                fg = NAVY if ci == 0 else DARK
                _cell_border(tcPr, "E3E8EF")
            fill = etree.SubElement(tcPr, qn("a:solidFill"))
            etree.SubElement(fill, qn("a:srgbClr")).set("val", bg)

            tf = cell.text_frame
            tf.clear()
            tf.word_wrap = True
            para = tf.paragraphs[0]
            para.alignment = PP_ALIGN.CENTER if use_sev else PP_ALIGN.LEFT
            size = size_pt + 1 if is_header else size_pt
            if URL_RE.search(text) and not is_header:
                _add_text_with_links(para, text, size, color=fg)
            else:
                _set_run(para.add_run(), text, size, bold=bold, color=fg)
    return sum(heights)


# ---------------------------------------------------------------------------
# Corps de slide : liste à libellés, puces, cartes
# ---------------------------------------------------------------------------

def _dl_layout(items: list[str], size_pt: float, width_in: float, pad: float = 0.2):
    """Liste « libellé | texte ». Renvoie (paires, largeur libellé, hauteurs de lignes)."""
    pairs = [_split_label(it) for it in items]
    label_w = max((_text_width(l, size_pt, True) for l, _ in pairs if l), default=0)
    label_w = min(max(label_w + 0.35, 1.6), 3.2)
    text_w = width_in - label_w
    heights = []
    for label, text in pairs:
        if label:
            lines = max(
                _count_lines([(label, True)], size_pt, label_w - 0.25),
                _count_lines([(text, False)], size_pt, text_w),
            )
        else:
            lines = _count_lines([(text, False)], size_pt, width_in)
        heights.append(lines * _line_h(size_pt) + pad)
    return pairs, label_w, heights


def _render_dl(slide, items: list[str], x: float, y: float, width_in: float, size_pt: float,
               pad: float = 0.2) -> float:
    pairs, label_w, heights = _dl_layout(items, size_pt, width_in, pad)
    cy = y
    for (label, text), h in zip(pairs, heights):
        if label:
            box = _textbox(slide, x, cy + pad / 2, label_w - 0.25, h - pad)
            box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            _set_run(box.text_frame.paragraphs[0].add_run(), label, size_pt, bold=True, color=NAVY)
            box = _textbox(slide, x + label_w, cy + pad / 2, width_in - label_w, h - pad)
        else:
            box = _textbox(slide, x, cy + pad / 2, width_in, h - pad)
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        _add_text_with_links(box.text_frame.paragraphs[0], text, size_pt, color=DARK)
        cy += h
        _rect(slide, x, cy - 0.01, width_in, 0.012, LINE)
    _rect(slide, x, y, 0.5, 0.03, ACCENT)
    return cy - y


def _bullets_height(items: list[str], size_pt: float, width_in: float, indent: float) -> float:
    total = 0.0
    for it in items:
        label, text = _split_label(it)
        segs = [(label + " : ", True), (text, False)] if label else [(text, False)]
        total += _count_lines(segs, size_pt, width_in - indent) * _line_h(size_pt) + size_pt * 0.45 / 72
    return total


def _render_bullets(slide, items: list[str], x: float, y: float, width_in: float, size_pt: float) -> float:
    indent = 0.3
    h = _bullets_height(items, size_pt, width_in, indent)
    box = _textbox(slide, x, y, width_in, h)
    tf = box.text_frame
    for i, it in enumerate(items):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.space_after = Pt(size_pt * 0.45)
        _bulletize(para, "1F6FD1", indent)
        label, text = _split_label(it)
        if label:
            _set_run(para.add_run(), label + " : ", size_pt, bold=True, color=NAVY)
        _add_text_with_links(para, text, size_pt, color=DARK)
    return h


def _uses_dl(items: list[str]) -> bool:
    if not items or len(items) > 14:
        return False
    labelled = sum(1 for it in items if _split_label(it)[0])
    return labelled / len(items) >= 0.6


def _render_cards(slide, items: list[str], top: float, bottom: float) -> None:
    n = len(items)
    cols = n if n <= 3 else 2
    rows = (n + cols - 1) // cols
    gap = 0.3
    card_w = (CONTENT_W - gap * (cols - 1)) / cols
    card_h = min((bottom - top - gap * (rows - 1)) / rows, 2.6)
    for i, it in enumerate(items):
        r, c = divmod(i, cols)
        x = MARGIN_X + c * (card_w + gap)
        y = top + r * (card_h + gap)
        _rect(slide, x, y, card_w, card_h, PANEL, rounded=True)
        _rect(slide, x, y + 0.3, 0.07, card_h - 0.6, ACCENT)
        num = _textbox(slide, x + 0.35, y + 0.28, 1.0, 0.35)
        _set_run(num.text_frame.paragraphs[0].add_run(), f"{i + 1:02d}", 14, bold=True, color=ACCENT)
        label, text = _split_label(it)
        box = _textbox(slide, x + 0.35, y + 0.7, card_w - 0.65, card_h - 0.9)
        tf = box.text_frame
        para = tf.paragraphs[0]
        if label:
            _set_run(para.add_run(), label, 17, bold=True, color=NAVY)
            para = tf.add_paragraph()
            para.space_before = Pt(6)
        _add_text_with_links(para, text, 15, color=DARK)


def _render_image(slide, img_path: Path, top: float, max_h: float) -> float:
    try:
        from PIL import Image as PILImage

        with PILImage.open(img_path) as im:
            iw, ih = im.size
    except Exception:  # noqa: BLE001
        iw, ih = 1225, 507
    pad = 0.15
    ratio = iw / ih if ih else 2.4
    h = max_h - 2 * pad
    w = h * ratio
    if w > CONTENT_W - 2 * pad:
        w = CONTENT_W - 2 * pad
        h = w / ratio
    x = (SLIDE_W - w) / 2
    _rect(slide, x - pad, top, w + 2 * pad, h + 2 * pad, PANEL, rounded=True, line=LINE)
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(top + pad), Inches(w), Inches(h))
    return h + 2 * pad


def _render_callout(slide, message: str, bottom: float) -> float:
    """Encadré « À retenir » posé au-dessus du pied de page. Renvoie son ordonnée haute."""
    size = 13
    label = "À RETENIR"
    message = re.sub(r"^\s*Message clé\s*:\s*", "", message, flags=re.IGNORECASE)
    text_w = CONTENT_W - 0.55 - _text_width(label + "   ", 10, True)
    lines = _count_lines([(_clean_md(message), True)], size, text_w)
    h = lines * _line_h(size) + 0.26
    top = bottom - h
    _rect(slide, MARGIN_X, top, CONTENT_W, h, ACCENT_SOFT)
    _rect(slide, MARGIN_X, top, 0.07, h, ACCENT)
    box = _textbox(slide, MARGIN_X + 0.3, top + 0.13, CONTENT_W - 0.45, h - 0.26)
    tf = box.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para = tf.paragraphs[0]
    run = para.add_run()
    _set_run(run, label + "   ", 10, bold=True, color=ACCENT)
    _letter_spacing(run, 120)
    _set_run(para.add_run(), message, size, bold=True, color=NAVY)
    return top


COMPETENCE_RE = re.compile(r"\s*·\s*(C\d+)\s*$")


def _render_header(slide, doc: SlideDoc) -> None:
    _rect(slide, 0, 0, SLIDE_W, 0.07, NAVY)
    logo_h = 0.55
    logo_x = SLIDE_W - MARGIN_X - logo_h
    _add_livecampus_logo(slide, logo_x, 0.42, logo_h)

    title = _clean_md(doc.title)
    competence = None
    m = COMPETENCE_RE.search(title)
    if m:
        competence = m.group(1)
        title = title[: m.start()].rstrip(" ·")

    right_limit = logo_x - 0.25
    if competence:
        chip_text = f"Compétence {competence}"
        chip_w = _text_width(chip_text, 12, True) + 0.4
        chip_x = right_limit - chip_w
        chip = _rect(slide, chip_x, 0.5, chip_w, 0.4, ACCENT_SOFT, rounded=True)
        chip.adjustments[0] = 0.5
        tf = chip.text_frame
        _no_insets(tf)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        para = tf.paragraphs[0]
        para.alignment = PP_ALIGN.CENTER
        _set_run(para.add_run(), chip_text, 12, bold=True, color=ACCENT)
        right_limit = chip_x - 0.3

    y = 0.38
    if doc.section:
        box = _textbox(slide, MARGIN_X, y, right_limit - MARGIN_X, 0.25)
        run = box.text_frame.paragraphs[0].add_run()
        _set_run(run, _clean_md(doc.section).upper(), 11, bold=True, color=ACCENT)
        _letter_spacing(run, 150)
        y += 0.32
    else:
        y += 0.12

    size = 26
    while size > 20 and _text_width(title, size, True) > right_limit - MARGIN_X:
        size -= 1
    box = _textbox(slide, MARGIN_X, y, right_limit - MARGIN_X, _line_h(size))
    _set_run(box.text_frame.paragraphs[0].add_run(), title, size, bold=True, color=NAVY)

    _rect(slide, MARGIN_X, 1.42, CONTENT_W, 0.012, LINE)


def _render_footer(slide, deck_label: str, index: int, total: int) -> None:
    _rect(slide, MARGIN_X, FOOTER_LINE_Y, CONTENT_W, 0.01, LINE)
    box = _textbox(slide, MARGIN_X, FOOTER_LINE_Y + 0.12, CONTENT_W - 1.2, 0.25)
    _set_run(box.text_frame.paragraphs[0].add_run(), deck_label, 9, color=MUTED)
    box = _textbox(slide, SLIDE_W - MARGIN_X - 1.2, FOOTER_LINE_Y + 0.12, 1.2, 0.25)
    para = box.text_frame.paragraphs[0]
    para.alignment = PP_ALIGN.RIGHT
    _set_run(para.add_run(), f"{index:02d}", 9, bold=True, color=NAVY)
    _set_run(para.add_run(), f"  /  {total:02d}", 9, color=MUTED)


def add_content_slide(prs: Presentation, doc: SlideDoc, *, index: int = 1, total: int = 1,
                      deck_label: str = "") -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _render_header(slide, doc)
    _render_footer(slide, deck_label, index, total)

    bottom = BODY_BOTTOM
    if doc.footer:
        bottom = _render_callout(slide, doc.footer, BODY_BOTTOM) - 0.25
    top = BODY_TOP
    avail = bottom - top
    items = doc.bullets or doc.subtitle_lines
    x, w = MARGIN_X, CONTENT_W

    if doc.images and not doc.tables:
        size = 13
        bullets_h = _bullets_height(items, size, w, 0.3) if items else 0.0
        img_h = _render_image(slide, doc.images[0], top, avail - (bullets_h + 0.25 if items else 0))
        if items:
            _render_bullets(slide, items, x, top + img_h + 0.25, w, size)

    elif items and doc.tables:
        use_dl = _uses_dl(items)
        steps = [(18, 17), (17, 16), (17, 15), (16, 15), (16, 14), (16, 13), (15, 13), (15, 12), (14, 12), (16, 12), (15, 11), (14, 11), (13, 11), (13, 10), (12, 10), (12, 9), (11, 9)]
        chosen = steps[-1]
        for b_size, t_size in steps:
            if use_dl:
                items_h = sum(_dl_layout(items, b_size, w)[2])
            else:
                items_h = _bullets_height(items, b_size, w, 0.3)
            tables_h = sum(_table_height(t, w, t_size) for t in doc.tables) + 0.25 * len(doc.tables)
            if items_h + tables_h <= avail:
                chosen = (b_size, t_size)
                break
        b_size, t_size = chosen
        if use_dl:
            cy = top + _render_dl(slide, items, x, top, w, b_size)
        else:
            cy = top + _render_bullets(slide, items, x, top, w, b_size)
        for t in doc.tables:
            cy += 0.25
            cy += _render_table(slide, t, x, cy, w, t_size)

    elif items:
        if len(items) <= 4:
            _render_cards(slide, items, top, bottom)
        elif _uses_dl(items):
            size, pad = 18, 0.2
            while size > 10 and sum(_dl_layout(items, size, w, pad)[2]) > avail:
                size -= 1
            if sum(_dl_layout(items, size, w, pad)[2]) > avail:
                pad = 0.1
            # Espace libre réparti entre les lignes (plafonné) pour éviter un bas de slide vide
            spare = avail - 0.15 - sum(_dl_layout(items, size, w, pad)[2])
            if spare > 0:
                pad = min(0.45, pad + spare / len(items))
            _render_dl(slide, items, x, top, w, size, pad)
        else:
            size = 18
            while size > 11 and _bullets_height(items, size, w, 0.3) > avail:
                size -= 1
            _render_bullets(slide, items, x, top, w, size)

    elif doc.tables:
        t_size = 13
        while t_size > 9 and sum(_table_height(t, w, t_size) + 0.25 for t in doc.tables) > avail:
            t_size -= 1
        cy = top
        for t in doc.tables:
            cy += _render_table(slide, t, x, cy, w, t_size) + 0.25

    _attach_notes(slide, doc)


LEXIQUE = """
## Lexique des termes cles -- BC01

> Definis ces termes avec precision si le jury te les pose. Explique comme a un DSI.

---

### Certifications & normes

**CSPN -- Certification de Securite de Premier Niveau**
Certification delivree par l'**ANSSI** sur un **produit / systeme cible (la TOE)**. Elle atteste qu'un produit resiste a un attaquant de niveau modere apres ~25 jours-homme d'evaluation par un **CESTI** agree. Version francaise allegee des Criteres Communs (CC). != ISO 27001 qui certifie l'*organisation*.

**ISO 27001**
Norme internationale pour le **Systeme de Management de la Securite de l'Information (SMSI)**. Certifie que l'*organisation* gere ses risques SI de facon systematique (politiques, procedures, revues internes). != CSPN qui certifie le *produit ou SI cible*.

**ISO 27002**
Recueil de 93 mesures de securite applicatives et organisationnelles. Les articles ss.8.25-8.31 couvrent la securite dans le cycle de developpement logiciel (SDLC). Reference pour construire un plan d'action correctif.

**NIS2 (Directive 2022/2555)**
Directive europeenne elargie. Obligations de cybersecurite et de notification d'incidents (< 24 h) pour les entites essentielles (OES). Le Ministere de la Justice = entite essentielle. Transposee en droit francais en 2024.

---

### Evaluation & audit

**TOE -- Target of Evaluation**
Perimetre exact soumis a la CSPN. Ici : SI judiciaire (portail + app dossiers + API + BDD sensible). Tout ce qui est hors TOE n'est pas evalue -- il faut le delimiter precisement dans la cible de securite.

**CESTI -- Centre d'Evaluation de la Securite des Technologies de l'Information**
Laboratoire prive agree ANSSI qui realise l'evaluation technique (~25 j/h). Exemples : Quarkslab, AMOSSYS, Thales SIX GTS. Son rapport est soumis a l'ANSSI qui delivre (ou non) le certificat CSPN.

**PASSI -- Prestataire d'Audit de Securite des SI**
Label ANSSI pour les prestataires d'audit. Un audit a blanc PASSI *avant* le CESTI valide la cible de securite et reduit les risques d'echec couteux.

**Boite grise**
Methode d'audit intermediaire : l'auditeur dispose de comptes applicatifs et de documentation partielle (schemas, API spec) mais pas du code source complet. Adapte aux SI sensibles (donnees judiciaires) pour limiter les risques de DoS.

**CVSS -- Common Vulnerability Scoring System**
Score standardise (0-10) mesurant la severite d'une vulnerabilite.
- >= 9.0 : Critique (ex : SQLi public sans auth = 9.8)
- 7.0-8.9 : Eleve
- 4.0-6.9 : Moyen
Trois composantes : Base (exploitabilite / impact), Temporelle (patch dispo ?), Environnementale (contexte SI).

---

### Methode de risque EBIOS RM

**EBIOS Risk Manager**
Methode d'analyse de risques de l'ANSSI (version 2018). 5 ateliers structures :
1. Atelier 1 -- Cadrage & socle de securite (perimetre, biens, niveau socle 0-3)
2. Atelier 2 -- Sources de risque (SR) & objectifs vises (OV)
3. Atelier 3 -- Scenarios strategiques (impact sur les VM)
4. Atelier 4 -- Scenarios operationnels (chemins d'attaque EE, vraisemblance)
5. Atelier 5 -- Traitement du risque (plan d'action, risques residuels)

**Valeur Metier (VM) vs Bien Support (BS)**
VM = ce que l'organisation veut *vraiment* proteger : un processus metier ou une information critique. Ex : "dossiers judiciaires" (VM1). BS = l'actif technique qui *heberge* la VM (serveur BDD, API, reseau). La distinction est fondamentale dans EBIOS RM.

**DICT**
Criteres de securite francais :
- **D**isponibilite : le SI fonctionne quand on en a besoin
- **I**nteGrite : les donnees n'ont pas ete alterees
- **C**onfidentialite : seules les personnes autorisees y acCedent
- **T**racabilite : toute action est enregistree et verifiable
Remplace le triptyque CIA (Confidentiality / Integrity / Availability) pour les SI etatiques.

**Socle ANSSI**
Ensemble de mesures de base evaluees sur une echelle 0-3 (0 = absent, 3 = implemente et controle). Un score < 2/3 sur un item valide l'existence d'un scenario d'attaque dans EBIOS.

**SR / EE**
- SR (Source de Risque) : l'acteur malveillant (cybercriminel, insider, Etat)
- EE (Evenement Elementaire) : chaque etape du chemin d'attaque
  EE.1 Connaitre -> EE.2 Rentrer -> EE.3 Trouver -> EE.4 Exploiter

---

### Vulnerabilites (OWASP Top 10:2025)

**SQLi -- Injection SQL (OWASP A05:2025 / CWE-89)**
L'attaquant insere du code SQL dans un champ de saisie. Si l'application concatene directement la saisie dans la requete (au lieu de requetes preparees), le moteur BDD execute le code malveillant.
Impact : lecture, modification, suppression de tables entieres. CVSS jusqu'a 9.8.
Remede : requetes preparees (PDO/ORM) + compte BDD en moindre privilege (SELECT/INSERT uniquement, 0 SUPERUSER).

**XSS -- Cross-Site Scripting (OWASP A05:2025 / CWE-79)**
Injection de code JavaScript malveillant dans une page web.
- XSS stocke : payload enregistre en BDD, execute pour chaque visiteur
- XSS reflechi : via un lien piege
Impact : vol de cookies de session, redirection, defacement.
Remede : echappement des sorties (htmlspecialchars), Content Security Policy (CSP), HttpOnly sur cookies.

**CSRF -- Cross-Site Request Forgery (OWASP A01:2025 / CWE-352)**
Forcer le navigateur d'un utilisateur authentifie a envoyer une requete non desiree (ex : modifier un dossier judiciaire depuis un site tiers). Exploite la confiance du serveur envers le navigateur.
Remede : jeton CSRF (synchronizer token pattern), SameSite=Strict sur les cookies.

**API sans authentification (OWASP A07:2025 / CWE-287)**
Endpoint API accessible sans credential valide. Permet l'acces direct aux donnees sans passer par le portail securise.
Impact : exfiltration de donnees judiciaires sans trace ni alerte. CVSS jusqu'a 9.1.
Remede : authentification JWT (JSON Web Token), API Gateway avec validation systematique, OAuth2.

---

### Outils d'audit

- **Burp Suite / OWASP ZAP** (couche Web/API) : proxy HTTP pour intercepter et modifier les requetes. Detection SQLi, XSS, CSRF, fuzzing.
- **Nessus / OpenVAS** (couche infra/reseau) : scanner CVE, mauvaises configurations, patchs manquants.
- **Semgrep** (SAST -- Static Application Security Testing) : analyse statique du code source. Detecte les patterns dangereux (concatenation SQL, entrees non validees) directement dans le code.
- **Trivy** (SCA -- Software Composition Analysis) : vulnerabilites dans images Docker et dependances (CVE dans librairies tierces).
- **SIEM** (Security Information and Event Management) : agregat et correlation des logs pour detecter les incidents en temps reel.

---

### References

- **OWASP ASVS** : Application Security Verification Standard. 3 niveaux (L1 opportuniste / L2 standard / L3 critique). Criteres verifiables pour l'audit applicatif.
- **RBAC** (Role-Based Access Control) : gestion des droits par roles (admin, juge, avocat) au lieu de par individu. Limite l'impact d'une compromission.
- **DMZ** (DeMilitarized Zone) : segment reseau protege par deux pare-feu, entre Internet et le reseau interne. Les serveurs exposes (portail web, SMTP, DNS) sont en DMZ. Le reseau interne (BDD sensible, messagerie) est derriere le second pare-feu.

---
"""


def write_revision_notes(bloc: str, docs: list[SlideDoc], out_path: Path) -> None:
    lines: list[str] = [
        f"# Note de revision orale -- {bloc}",
        "",
        "> A relire avant / pendant les 10 min devant le jury. "
        "Ce qui est sur la slide reste court ; ici : ce qu'il faut **dire**. ",
        "",
        f"- Candidat : **MASIA Antoine**",
        f"- Support : `MASIA-Antoine-soutenance-{bloc}.pptx`",
        f"- Nombre de slides : **{len(docs)}**",
        "",
        "---",
        "",
        LEXIQUE,
        "",
        "---",
        "",
        "## Notes orales -- slide par slide",
        "",
        "---",
        "",
    ]

    for i, doc in enumerate(docs, start=1):
        lines.append(f"## Slide {i} -- {doc.title}")
        lines.append("")
        lines.append(f"*Fichier source :* `{doc.path.name}`")
        if doc.footer:
            lines.append("")
            lines.append(f"**Message cle (footer) :** {doc.footer}")
        lines.append("")
        lines.append("### A mentionner a l'oral")
        lines.append("")
        if doc.oral_notes:
            for note in doc.oral_notes:
                lines.append(f"- {note}")
        else:
            lines.append("- *[A completer dans le Markdown : section `## Notes oral`]*")
        lines.append("")
        if doc.bullets:
            lines.append("### Rappels affiches sur la slide")
            lines.append("")
            for b in doc.bullets:
                lines.append(f"- {b}")
            lines.append("")
        lines.append("---")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")

def _write_app_props(pptx_path: Path, n_slides: int) -> None:
    """Remplace le docProps/app.xml du modèle python-pptx (4:3, 0 slide)."""
    app_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        "<Application>Microsoft Office PowerPoint</Application>"
        "<PresentationFormat>Widescreen</PresentationFormat>"
        f"<Slides>{n_slides}</Slides><Notes>{n_slides}</Notes>"
        "<AppVersion>16.0000</AppVersion></Properties>"
    )
    tmp = pptx_path.with_suffix(".tmp")
    with zipfile.ZipFile(pptx_path) as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = app_xml.encode() if item.filename == "docProps/app.xml" else src.read(item.filename)
            dst.writestr(item, data)
    tmp.replace(pptx_path)


def build(bloc: str, output: Path | None = None) -> tuple[Path, Path]:
    bloc_dir = ROOT / bloc
    slides_dir = bloc_dir / "slides"
    if not slides_dir.is_dir():
        raise SystemExit(f"Dossier introuvable : {slides_dir}")

    docs = load_slides(slides_dir)
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    prs.part._element.find(qn("p:sldSz")).attrib.pop("type", None)

    title_doc = next((d for d in docs if d.slide_type == "title"), None)
    bloc_code = "BC" + bloc.split("-")[-1].zfill(2)
    deck_label = f"MASIA Antoine  ·  RNCP37173 — {bloc_code}"
    if title_doc:
        deck_label += f"  ·  {_clean_md(title_doc.title)}"

    now = datetime.now(timezone.utc).replace(microsecond=0, tzinfo=None)
    core = prs.core_properties
    core.title = f"Soutenance RNCP37173 — {bloc_code}"
    core.author = core.last_modified_by = "MASIA Antoine"
    core.subject = _clean_md(title_doc.title) if title_doc else ""
    core.comments = ""
    core.created = core.modified = now
    core.revision = 1
    for i, doc in enumerate(docs, start=1):
        if doc.slide_type == "title":
            add_title_slide(prs, doc)
        else:
            add_content_slide(prs, doc, index=i, total=len(docs), deck_label=deck_label)

    out_dir = ROOT / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    pptx_path = output or (out_dir / f"MASIA-Antoine-soutenance-{bloc}.pptx")
    pptx_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(pptx_path)
    _write_app_props(pptx_path, len(docs))

    notes_path = out_dir / f"notes-revision-{bloc}.md"
    # Prefer curated learning notes if present (doc d'apprentissage)
    curated = bloc_dir / "contenu" / "notes-apprentissage.md"
    if curated.is_file():
        notes_path.write_text(curated.read_text(encoding="utf-8"), encoding="utf-8")
    else:
        write_revision_notes(bloc, docs, notes_path)

    pdf_path = out_dir / f"notes-revision-{bloc}.pdf"
    try:
        from generate_notes_pdf import write_pdf_from_markdown

        write_pdf_from_markdown(notes_path, pdf_path)
    except Exception as exc:  # noqa: BLE001 — ne bloque pas le PPTX
        print(f"WARN — PDF notes non généré : {exc}")
        pdf_path = None

    qa_src = bloc_dir / "contenu" / "questions-reponses.md"
    if qa_src.is_file():
        qa_md = out_dir / f"questions-reponses-{bloc}.md"
        qa_md.write_text(qa_src.read_text(encoding="utf-8"), encoding="utf-8")
        try:
            from generate_notes_pdf import write_pdf_from_markdown

            print(f"OK — {write_pdf_from_markdown(qa_md)}")
        except Exception as exc:  # noqa: BLE001
            print(f"WARN — PDF questions-réponses non généré : {exc}")

    return pptx_path, notes_path, pdf_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Génère un PPTX + notes de révision (Markdown + PDF) depuis un bloc."
    )
    parser.add_argument("bloc", choices=["bloc-1", "bloc-2"], help="Bloc à exporter")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Chemin du fichier .pptx (défaut : output/MASIA-Antoine-soutenance-<bloc>.pptx)",
    )
    args = parser.parse_args()

    pptx_path, notes_path, pdf_path = build(args.bloc, args.output)
    print(f"OK — {pptx_path}")
    print(f"OK — {notes_path}")
    if pdf_path:
        print(f"OK — {pdf_path}")
    print(f"Slides lues depuis : {ROOT / args.bloc / 'slides'}")
    print("Import Google Slides : Fichier → Importer des diapositives → charger le .pptx")


if __name__ == "__main__":
    main()
