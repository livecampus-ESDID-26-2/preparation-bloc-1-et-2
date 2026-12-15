#!/usr/bin/env python3
"""Dessine le schéma des flux applicatifs SecureDev (annexe 3) en PNG."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "schema-flux-applications.png"

W, H = 2000, 590
NAVY = (15, 44, 89)
ACCENT = (31, 111, 209)
DARK = (31, 41, 55)
MUTED = (107, 114, 128)
LINE = (209, 213, 219)
PANEL = (244, 247, 251)
RED, RED_BG = (185, 28, 28), (253, 236, 236)
GREEN, GREEN_BG = (21, 128, 61), (232, 245, 236)
WHITE = (255, 255, 255)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / ("Arial Bold.ttf" if bold else "Arial.ttf")), size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, cx, top, text, fnt, fill, max_w, gap=8) -> int:
    y = top
    for line in wrap(draw, text, fnt, max_w):
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def tag(draw, cx, top, width, label, text, fg, bg) -> None:
    f_label, f_text = font(26, True), font(26)
    lines = wrap(draw, text, f_text, width - 40)
    h = 24 + (len(lines) + 1) * 34 + 12
    draw.rounded_rectangle((cx - width / 2, top, cx + width / 2, top + h), 14, fill=bg, outline=fg, width=2)
    draw.text((cx - width / 2 + 20, top + 16), label, font=f_label, fill=fg)
    y = top + 16 + 34
    for line in lines:
        draw.text((cx - width / 2 + 20, y), line, font=f_text, fill=DARK)
        y += 34


def arrow_head(draw, tip, direction, color, size=26) -> None:
    x, y = tip
    d = 1 if direction == "right" else -1
    draw.polygon([(x, y), (x - d * size, y - size * 0.6), (x - d * size, y + size * 0.6)], fill=color)


def double_arrow(draw, x1, x2, y, color) -> None:
    draw.line((x1 + 20, y, x2 - 20, y), fill=color, width=8)
    arrow_head(draw, (x1, y), "left", color)
    arrow_head(draw, (x2, y), "right", color)


def app_box(draw, x0, x1, top, bottom, code, title, subtitle, central=False) -> None:
    fill, fg, sub = (NAVY, WHITE, (200, 214, 235)) if central else (WHITE, NAVY, MUTED)
    draw.rounded_rectangle((x0, top, x1, bottom), 22, fill=fill, outline=NAVY, width=4)
    cx = (x0 + x1) / 2
    y = text_block(draw, cx, top + 34, code, font(46, True), fg, x1 - x0 - 40)
    y = text_block(draw, cx, y + 6, title, font(30, True), fg, x1 - x0 - 50, gap=6)
    text_block(draw, cx, y + 8, subtitle, font(26), sub, x1 - x0 - 50, gap=6)


def actor(draw, cx, label) -> None:
    fnt = font(26, True)
    w = draw.textlength(label, font=fnt) + 44
    draw.rounded_rectangle((cx - w / 2, 20, cx + w / 2, 78), 29, fill=PANEL, outline=LINE, width=2)
    draw.text((cx - w / 2 + 22, 34), label, font=fnt, fill=ACCENT)
    draw.line((cx, 80, cx, 128), fill=ACCENT, width=5)
    draw.polygon([(cx, 146), (cx - 14, 124), (cx + 14, 124)], fill=ACCENT)


def main() -> None:
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    top, bottom = 150, 380
    boxes = {"A": (20, 460), "B": (780, 1220), "C": (1540, 1980)}
    centers = {k: (x0 + x1) / 2 for k, (x0, x1) in boxes.items()}

    actor(draw, centers["A"], "Utilisateurs")
    actor(draw, centers["B"], "Clients externes")
    actor(draw, centers["C"], "Équipes internes")

    app_box(draw, *boxes["A"], top, bottom, "App A", "Portail utilisateur", "Gestion des informations utilisateurs")
    app_box(draw, *boxes["B"], top, bottom, "API B", "Données clients", "Point central : les 2 flux y passent", central=True)
    app_box(draw, *boxes["C"], top, bottom, "App C", "Outil de gestion de projets", "Usage interne")

    mid = (top + bottom) / 2
    for left, right, label, control in (
        ("A", "B", "Données clients", "Contrôle d'accès + validation des entrées"),
        ("B", "C", "Données de projet", "Accès sécurisé + surveillance continue"),
    ):
        x1, x2 = boxes[left][1] + 18, boxes[right][0] - 18
        cx = (x1 + x2) / 2
        double_arrow(draw, x1, x2, mid, ACCENT)
        text_block(draw, cx, mid - 64, label, font(28, True), NAVY, x2 - x1 + 40)
        text_block(draw, cx, mid + 26, control, font(25, True), GREEN, x2 - x1 + 10, gap=6)

    tag(draw, centers["A"], 405, 440, "Faille audit :", "Absence de MFA · pas de validation des entrées (risque SQLi)", RED, RED_BG)
    tag(draw, centers["B"], 405, 440, "Faille audit :", "Manque de contrôle d'accès · injections SQL sur API exposées", RED, RED_BG)
    tag(draw, centers["C"], 405, 440, "Faille audit :", "Aucun test de sécurité automatisé", RED, RED_BG)

    img.save(OUT, optimize=True)
    print(f"OK — {OUT}")


if __name__ == "__main__":
    main()
