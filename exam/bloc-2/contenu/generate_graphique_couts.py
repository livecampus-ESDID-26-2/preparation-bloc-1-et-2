#!/usr/bin/env python3
"""Graphique : coût de la formation des 50 développeurs vs coût théorique d'une fuite de données."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "graphique-couts-formation-vs-faille.png"

W, H = 1800, 560
NAVY = (15, 44, 89)
ACCENT = (31, 111, 209)
DARK = (31, 41, 55)
MUTED = (107, 114, 128)
LINE = (209, 213, 219)
PANEL = (244, 247, 251)
WHITE = (255, 255, 255)
RED_TEXT = (153, 27, 27)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")

# Hypothèses : développeur 50 €/h chargé, formateur 1 500 €/jour (750 € l'atelier de 3 h)
FORMATION = [
    ("Temps des devs (455 h)", 22_750),
    ("Formateur (14 ateliers)", 10_500),
    ("Supports, labs, RGAA", 9_000),
]
PAR_PERSONNE = [
    ("Débutant (15 pers., 7 h)", 740),
    ("Intermédiaire (25 pers., 10 h)", 890),
    ("Avancé (10 pers., 10 h)", 890),
]
INCIDENT = [  # du bas vers le haut de la barre
    ("Réponse à incident", 30_000, (127, 29, 29)),
    ("Arrêt + correction urgente", 40_000, (185, 28, 28)),
    ("Juridique + notifications", 20_000, (220, 38, 38)),
    ("Amende CNIL (PME)", 100_000, (239, 68, 68)),
    ("Perte de clients", 200_000, (248, 113, 113)),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / ("Arial Bold.ttf" if bold else "Arial.ttf")), size)


def euros(value: int) -> str:
    return f"{value:,}".replace(",", " ") + " €"


def centered(draw, cx, y, text, fnt, fill) -> None:
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def row(draw, x0, x1, y, label, value, fnt_l, fnt_v, color=DARK, value_color=NAVY) -> None:
    draw.text((x0, y), label, font=fnt_l, fill=color)
    draw.text((x1 - draw.textlength(value, font=fnt_v), y), value, font=fnt_v, fill=value_color)


def main() -> None:
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)

    total_formation = sum(v for _, v in FORMATION)
    total_incident = sum(v for _, v, _ in INCIDENT)
    base_y, top_y = 480, 82
    scale = (base_y - top_y) / total_incident
    bar_w = 180
    x_form, x_inc = 205, 520

    draw.line((40, base_y, x_inc + bar_w / 2 + 20, base_y), fill=LINE, width=3)

    # Barre formation
    h = total_formation * scale
    draw.rectangle((x_form - bar_w / 2, base_y - h, x_form + bar_w / 2, base_y), fill=ACCENT)
    centered(draw, x_form, base_y - h - 52, "≈ " + euros(total_formation), font(40, True), ACCENT)
    centered(draw, x_form, base_y + 14, "Former 50 devs", font(34, True), NAVY)

    # Barre incident empilée + étiquettes à droite
    y = base_y
    mids = []
    for label, value, color in INCIDENT:
        seg = value * scale
        draw.rectangle((x_inc - bar_w / 2, y - seg, x_inc + bar_w / 2, y), fill=color, outline=WHITE, width=2)
        mids.append((y - seg / 2, label, value, color))
        y -= seg
    centered(draw, x_inc, y - 52, "≈ " + euros(total_incident), font(40, True), RED_TEXT)
    centered(draw, x_inc, base_y + 14, "1 fuite de données", font(34, True), NAVY)

    gap = 44
    positions = [m[0] for m in mids]
    for i in range(1, len(positions)):
        positions[i] = min(positions[i], positions[i - 1] - gap)
    lab_x = x_inc + bar_w / 2 + 40
    f_lab, f_val = font(31), font(31, True)
    for (mid, label, value, color), ly in zip(mids, positions):
        draw.line((x_inc + bar_w / 2 + 6, mid, lab_x - 12, ly + 18), fill=color, width=3)
        draw.text((lab_x, ly), label + " : ", font=f_lab, fill=DARK)
        draw.text((lab_x + draw.textlength(label + " : ", font=f_lab), ly), euros(value), font=f_val, fill=RED_TEXT)

    # Ratio
    ratio = round(total_incident / total_formation)
    lines = ["Une fuite coûte", f"≈ {ratio} fois la formation"]
    f_pill = font(32, True)
    pw = max(draw.textlength(t, font=f_pill) for t in lines) + 50
    draw.rounded_rectangle((x_form - pw / 2, 120, x_form + pw / 2, 232), 24, fill=(253, 236, 236), outline=RED_TEXT, width=2)
    for i, t in enumerate(lines):
        centered(draw, x_form, 136 + i * 42, t, f_pill, RED_TEXT)

    # Panneau coût par personne
    px0, px1 = 1230, 1790
    draw.rounded_rectangle((px0, 10, px1, 550), 22, fill=PANEL, outline=LINE, width=2)
    ix0, ix1 = px0 + 28, px1 - 28
    draw.text((ix0, 30), "Coût par personne", font=font(36, True), fill=NAVY)
    y = 90
    for label, value in PAR_PERSONNE:
        row(draw, ix0, ix1, y, label, euros(value), font(30), font(30, True))
        y += 48
    draw.line((ix0, y + 4, ix1, y + 4), fill=LINE, width=2)
    row(draw, ix0, ix1, y + 18, "Moyenne", euros(round(total_formation / 50)), font(32, True), font(32, True),
        color=ACCENT, value_color=ACCENT)
    y += 96
    draw.text((ix0, y), f"Détail des {euros(total_formation)}", font=font(32, True), fill=NAVY)
    y += 52
    for label, value in FORMATION:
        row(draw, ix0, ix1, y, label, euros(value), font(29), font(29, True), color=MUTED)
        y += 46

    img.save(OUT, optimize=True)
    print(f"OK — {OUT}")


if __name__ == "__main__":
    main()
