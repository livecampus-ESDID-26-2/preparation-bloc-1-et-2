# Exam — Soutenances orales BC01 & BC02

Dossier de travail pour les épreuves RNCP37173.  
Les PowerPoint générés sont le **support de présentation orale devant le jury** (durée cible : ~10 min).

```
exam/
├── generate_pptx.py      # Markdown slides → PPTX (+ notes MD/PDF)
├── generate_notes_pdf.py # Notes Markdown → PDF lisible (A4)
├── preview_pptx.py       # Aperçu PNG des slides + détection des débordements
├── requirements.txt
├── output/               # PPTX + notes MD + notes PDF
├── bloc-1/               # BC01 — Audit, EBIOS RM, CSPN
│   ├── contenu/          # énoncé & docs officiels de l'exam
│   └── slides/           # 1 fichier .md = 1 slide
└── bloc-2/               # BC02 — Politique, formation, RGAA
    ├── contenu/
    └── slides/
```

## Générer un PowerPoint

```bash
cd exam
source .venv/bin/activate   # ou : python3 -m venv .venv && pip install -r requirements.txt
python generate_pptx.py bloc-1
python generate_pptx.py bloc-2
```

→ produit dans `output/` :
- `MASIA-Antoine-soutenance-bloc-1.pptx` (ou `bloc-2`) — nommé nom + prénom (consigne du sujet)
- `notes-revision-bloc-1.md` — détail oral / apprentissage
- `notes-revision-bloc-1.pdf` — même contenu, PDF A4 lisible (titres navy, tableaux, pages)
- `questions-reponses-bloc-1.md` / `.pdf` — explication de chaque terme des slides (source : `bloc-1/contenu/questions-reponses.md`)

PDF seuls (sans régénérer le PPTX) :

```bash
PYTHONPATH=.vendor python3 generate_notes_pdf.py all      # les deux blocs
PYTHONPATH=.vendor python3 generate_notes_pdf.py bloc-1
```

**Import Google Slides :** Fichier → Importer des diapositives → charger le `.pptx`

Aperçu des slides en PNG (sans PowerPoint) et détection des textes qui débordent :

```bash
.venv/bin/python preview_pptx.py output/MASIA-Antoine-soutenance-bloc-1.pptx .preview/bloc-1
```

## Convention slides Markdown

Voir le README de chaque bloc. En résumé :
- `# Titre` + listes `-` → contenu affiché ; un titre finissant par `· C1` affiche la pastille « Compétence C1 »
- front matter `section:` → surtitre de partie · `footer:` → encadré « À retenir »
- puces « Libellé : texte » → liste à libellés ; 4 puces ou moins → cartes
- section `## Notes oral` → **note de révision** (et notes du présentateur dans le PPTX)
