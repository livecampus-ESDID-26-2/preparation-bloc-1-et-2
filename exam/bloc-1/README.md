# Bloc 1 — BC01 (Audit, EBIOS RM & CSPN)

## Format de restitution

| Élément | Consignes |
|---|---|
| **Support** | PowerPoint (importable dans Google Slides) |
| **Durée orale** | **10 minutes** |
| **Posture** | Consultant / expert sécurité face au jury |
| **Compétences** | **C1 → C5** |

### Règles slides (10 min)

- Environ **8 à 10 slides** (1 message clé par slide)
- 3 à 5 bullets courts — zéro pavé
- Tu commentes à l’oral, tu ne récites pas

## Organisation de ce dossier

| Dossier | Usage |
|---|---|
| [`contenu/`](contenu/) | Dépose ici l’**énoncé**, annexes et consignes officielles de l’exam |
| [`slides/`](slides/) | **1 fichier Markdown = 1 slide** (ordre alphabétique / numérique du nom) |

## Convention Markdown (1 slide)

```markdown
---
type: content
footer: Message clé à retenir
---

# Titre de la slide

- Point 1
- Point 2
- Point 3
```

- `type: title` → slide de couverture (lignes sous le `#` = sous-titre)
- `type: content` → slide classique (défaut)
- `footer:` ou une ligne `> …` → pied de slide

Préfixe les fichiers pour l’ordre : `01-…md`, `02-…md`, …

## Générer le PowerPoint

```bash
cd exam
source .venv/bin/activate
python generate_pptx.py bloc-1
```

→ `output/soutenance-bloc-1.pptx`

## Checklist contenu exam

- [ ] Énoncé officiel BC01 dans `contenu/`
- [ ] Annexes / données du sujet
- [ ] Consignes (délais, barème, règles IA…)
- [ ] Slides Markdown complétées avec le sujet réel
- [ ] PPTX généré dans `output/` et importé dans Google Slides
