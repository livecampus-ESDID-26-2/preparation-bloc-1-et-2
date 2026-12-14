#!/usr/bin/env python3
"""
Aperçu approximatif d'un PPTX en PNG (sans PowerPoint ni LibreOffice).

Dessine formes, images, zones de texte (Arial, retour à la ligne) et tableaux
(lignes agrandies selon le contenu), puis signale les textes qui débordent.

Usage :
    python preview_pptx.py output/MASIA-Antoine-soutenance-bloc-1.pptx [dossier_sortie]
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn

SCALE = 120  # pixels par pouce
EMU_PER_IN = 914400
FONTS = {
    False: "/System/Library/Fonts/Supplemental/Arial.ttf",
    True: "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
}
_font_cache: dict[tuple[int, bool], ImageFont.FreeTypeFont] = {}


def px(emu) -> float:
    return emu / EMU_PER_IN * SCALE


def font(size_pt: float, bold: bool) -> ImageFont.FreeTypeFont:
    key = (int(round(size_pt * SCALE / 72)), bold)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONTS[bold], key[0])
    return _font_cache[key]


def rgb(color, default=(31, 41, 55)):
    try:
        c = color.rgb
        return (c[0], c[1], c[2]) if c is not None else default
    except Exception:  # noqa: BLE001
        return default


def layout_paragraph(para, width_px: float):
    """Découpe un paragraphe en lignes : [(tokens, largeur, hauteur)], tokens = (texte, police, couleur)."""
    pPr = para._p.find(qn("a:pPr"))
    mar_l = int(pPr.get("marL", "0")) if pPr is not None else 0
    indent = int(pPr.get("indent", "0")) if pPr is not None else 0
    bullet = None
    if pPr is not None and pPr.find(qn("a:buChar")) is not None:
        clr = pPr.find(qn("a:buClr"))
        hexv = clr.find(qn("a:srgbClr")).get("val") if clr is not None else "1F2937"
        bullet = (pPr.find(qn("a:buChar")).get("char"), tuple(int(hexv[i:i + 2], 16) for i in (0, 2, 4)))

    tokens = []
    max_size = 12.0
    for run in para.runs:
        size = run.font.size.pt if run.font.size else 18.0
        max_size = max(max_size, size)
        f = font(size, bool(run.font.bold))
        col = rgb(run.font.color)
        for part in run.text.replace("\n", " ").split(" "):
            tokens.append((part, f, col))
            tokens.append((" ", f, col))
    if tokens:
        tokens.pop()

    avail = width_px - px(mar_l)
    lines, line, lw = [], [], 0.0
    for text, f, col in tokens:
        w = f.getlength(text)
        if text != " " and line and lw + w > avail:
            while line and line[-1][0] == " ":
                lw -= line[-1][1].getlength(" ")
                line.pop()
            lines.append((line, lw))
            line, lw = [], 0.0
        if text == " " and not line:
            continue
        line.append((text, f, col))
        lw += w
    if line or not lines:
        lines.append((line, lw))
    line_h = max_size * 1.2 * SCALE / 72
    return lines, line_h, px(mar_l), px(mar_l + indent), bullet


def draw_text_frame(draw, tf, x, y, w, h, *, anchor_default="t") -> float:
    """Dessine un cadre de texte, renvoie la hauteur de texte utilisée (px)."""
    body = tf._txBody.find(qn("a:bodyPr"))
    ins = {k: px(int(body.get(k))) if body is not None and body.get(k) else d
           for k, d in (("lIns", 0.1 * SCALE), ("rIns", 0.1 * SCALE), ("tIns", 0.05 * SCALE), ("bIns", 0.05 * SCALE))}
    anchor = (body.get("anchor") if body is not None else None) or anchor_default
    inner_w = w - ins["lIns"] - ins["rIns"]

    blocks, total = [], 0.0
    for para in tf.paragraphs:
        lines, lh, mar, first, bullet = layout_paragraph(para, inner_w)
        before = para.space_before.pt * SCALE / 72 if para.space_before is not None else 0
        after = para.space_after.pt * SCALE / 72 if para.space_after is not None else 0
        blocks.append((para, lines, lh, mar, first, bullet, before, after))
        total += before + lh * len(lines) + after

    cy = y + ins["tIns"]
    inner_h = h - ins["tIns"] - ins["bIns"]
    if anchor == "ctr":
        cy += max(0.0, (inner_h - total) / 2)
    elif anchor == "b":
        cy += max(0.0, inner_h - total)

    for para, lines, lh, mar, first, bullet, before, after in blocks:
        cy += before
        align = para.alignment
        for li, (toks, lw) in enumerate(lines):
            if align == PP_ALIGN.CENTER:
                cx = x + ins["lIns"] + (inner_w - lw) / 2
            elif align == PP_ALIGN.RIGHT:
                cx = x + ins["lIns"] + inner_w - lw
            else:
                cx = x + ins["lIns"] + mar
            if li == 0 and bullet and toks:
                bf = font(toks[0][1].size * 72 / SCALE * 0.7, False)
                draw.text((x + ins["lIns"] + first, cy + lh * 0.18), bullet[0], font=bf, fill=bullet[1])
            for text, f, col in toks:
                draw.text((cx, cy + (lh - f.size * 1.15) / 2), text, font=f, fill=col)
                cx += f.getlength(text)
            cy += lh
        cy += after
    return total + ins["tIns"] + ins["bIns"]


def shape_fill(shape):
    try:
        if shape.fill.type == MSO_FILL.SOLID:
            return rgb(shape.fill.fore_color)
    except Exception:  # noqa: BLE001
        pass
    return None


def shape_line(shape):
    try:
        if shape.line.fill.type == MSO_FILL.SOLID:
            return rgb(shape.line.color), max(1, int(round((shape.line.width.pt or 0.75) * SCALE / 72)))
    except Exception:  # noqa: BLE001
        pass
    return None


def cell_fill(cell):
    tcPr = cell._tc.find(qn("a:tcPr"))
    if tcPr is not None:
        fill = tcPr.find(qn("a:solidFill"))
        if fill is not None and fill.find(qn("a:srgbClr")) is not None:
            v = fill.find(qn("a:srgbClr")).get("val")
            return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))
    return (255, 255, 255)


def render_table(img, draw, shape, warnings, idx):
    tbl = shape.table
    x0, y0 = px(shape.left), px(shape.top)
    widths = [px(c.width) for c in tbl.columns]
    # Les marges et l'ancrage d'une cellule vivent dans tcPr : on les recopie dans
    # bodyPr pour que draw_text_frame mesure et dessine avec les vraies valeurs.
    for row in tbl.rows:
        for cell in row.cells:
            body = cell.text_frame._txBody.find(qn("a:bodyPr"))
            tcPr = cell._tc.find(qn("a:tcPr"))
            if body is None:
                continue
            for k, v in (("lIns", cell.margin_left or 91440), ("rIns", cell.margin_right or 91440),
                         ("tIns", cell.margin_top or 45720), ("bIns", cell.margin_bottom or 45720)):
                body.set(k, str(int(v)))
            body.set("anchor", tcPr.get("anchor", "t") if tcPr is not None else "t")

    cy = y0
    scratch = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for row in tbl.rows:
        need = px(row.height)
        for ci, cell in enumerate(row.cells):
            need = max(need, draw_text_frame(scratch, cell.text_frame, 0, 0, widths[ci], 10))
        cx = x0
        for ci, cell in enumerate(row.cells):
            draw.rectangle([cx, cy, cx + widths[ci], cy + need], fill=cell_fill(cell), outline=(227, 232, 239))
            draw_text_frame(draw, cell.text_frame, cx, cy, widths[ci], need)
            cx += widths[ci]
        cy += need
    planned = y0 + px(shape.height)
    if cy - planned > 4:
        warnings.append(f"slide {idx}: tableau plus haut que prévu de {(cy - planned) / SCALE:.2f} in")
    return cy


def render(pptx_path: Path, out_dir: Path) -> list[Path]:
    prs = Presentation(str(pptx_path))
    W, H = int(px(prs.slide_width)), int(px(prs.slide_height))
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs, warnings = [], []
    for idx, slide in enumerate(prs.slides, start=1):
        img = Image.new("RGB", (W, H), "white")
        draw = ImageDraw.Draw(img)
        boxes = []
        for shape in slide.shapes:
            x, y = px(shape.left), px(shape.top)
            w, h = px(shape.width), px(shape.height)
            if shape.has_table if hasattr(shape, "has_table") else False:
                bottom = render_table(img, draw, shape, warnings, idx)
                boxes.append(("table", y, bottom))
                continue
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                pic = Image.open(io.BytesIO(shape.image.blob)).convert("RGBA").resize((max(1, int(w)), max(1, int(h))))
                try:
                    oval = shape.auto_shape_type == MSO_SHAPE.OVAL
                except Exception:  # noqa: BLE001
                    oval = False
                if oval:
                    mask = Image.new("L", pic.size, 0)
                    ImageDraw.Draw(mask).ellipse([0, 0, pic.size[0] - 1, pic.size[1] - 1], fill=255)
                    alpha = Image.composite(pic.split()[3], Image.new("L", pic.size, 0), mask)
                    pic.putalpha(alpha)
                img.paste(pic, (int(x), int(y)), pic)
                continue
            fill = shape_fill(shape) if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE else None
            line = shape_line(shape) if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE else None
            if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and (fill or line):
                kind = shape.auto_shape_type
                box = [x, y, x + w, y + h]
                kw = {"fill": fill, "outline": line[0] if line else None, "width": line[1] if line else 1}
                if kind == MSO_SHAPE.OVAL:
                    draw.ellipse(box, **kw)
                elif kind == MSO_SHAPE.ROUNDED_RECTANGLE:
                    r = shape.adjustments[0] * min(w, h) if len(shape.adjustments) else 0.16 * min(w, h)
                    draw.rounded_rectangle(box, radius=r, **kw)
                else:
                    draw.rectangle(box, **kw)
            if shape.has_text_frame and shape.text_frame.text.strip():
                used = draw_text_frame(draw, shape.text_frame, x, y, w, h)
                if shape.shape_type == MSO_SHAPE_TYPE.TEXT_BOX and used - h > 0.06 * SCALE:
                    warnings.append(
                        f"slide {idx}: texte qui déborde de {(used - h) / SCALE:.2f} in — "
                        f"« {shape.text_frame.text[:50]} »"
                    )
                boxes.append(("text", y, y + max(h, used)))
        # Contenu qui empiète sur le pied de page (ligne à 7.0 in)
        for kind, top, bottom in boxes:
            if top < 6.95 * SCALE and bottom > 7.0 * SCALE:
                warnings.append(f"slide {idx}: {kind} descend jusqu'à {bottom / SCALE:.2f} in (pied de page à 7.00)")
        out = out_dir / f"slide-{idx:02d}.png"
        img.save(out)
        outputs.append(out)
    print("\n".join(warnings) if warnings else "Aucun débordement détecté.")
    return outputs


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = Path(sys.argv[1])
    dest = Path(sys.argv[2]) if len(sys.argv) > 2 else src.parent / "preview" / src.stem
    for p in render(src, dest):
        print(p)
