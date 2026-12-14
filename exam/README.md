# Exam — Soutenances BC01 & BC02

Dossier de travail pour les épreuves RNCP37173.

```
exam/
├── generate_pptx.py      # générateur commun (Markdown → PowerPoint)
├── requirements.txt
├── output/               # PowerPoint générés (.pptx)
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

→ produit `output/soutenance-bloc-1.pptx` (ou `soutenance-bloc-2.pptx`)

**Import Google Slides :** Fichier → Importer des diapositives → charger le `.pptx`

## Convention slides Markdown

Voir le README de chaque bloc. En résumé : un fichier `slides/01-titre.md`, `02-….md`, etc. ; le `# Titre` devient le titre de slide ; les listes `-` deviennent les bullets.
