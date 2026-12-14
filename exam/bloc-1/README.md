# Bloc 1 — BC01 (Audit, EBIOS RM & CSPN)

## Format de restitution

Les slides sont le **support de ton oral devant le jury** (pas un document à lire seul). Tu présentes, tu argumentes ; le PowerPoint illustre.

| Élément | Consignes |
|---|---|
| **Public** | Jury RNCP (1 pédagogique + 2 professionnels externes) |
| **Support** | PowerPoint / Google Slides projeté pendant l’oral |
| **Durée orale** | **10 minutes** |
| **Posture** | Consultant / expert sécurité face au jury |
| **Compétences** | **C1 → C5** |

### Règles slides (oral 10 min)

- Environ **8 à 10 slides** (1 message clé par slide)
- 3 à 5 bullets courts — zéro pavé (le détail se dit à l’oral)
- Tu **commentes** devant le jury, tu ne récites pas les bullets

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

## Notes oral

- Ce qu’il faut dire / nuancer devant le jury
- Pièges à anticiper
```

- `type: title` → slide de couverture (lignes sous le `#` = sous-titre)
- `type: content` → slide classique (défaut)
- `footer:` ou une ligne `> …` → pied de slide
- `## Notes oral` → **note de révision** générée dans `output/` (+ notes PPTX)

Préfixe les fichiers pour l’ordre : `01-…md`, `02-…md`, …

## Générer le PowerPoint

```bash
cd exam
source .venv/bin/activate
python generate_pptx.py bloc-1
```

→ `output/MASIA-Antoine-soutenance-bloc-1.pptx` + `output/notes-revision-bloc-1.md`

## Checklist contenu exam

- [x] Énoncé officiel BC01 dans `contenu/` (`esdid262bloc1sujet1.pdf` + `sujet-bc01.md`)
- [x] Schéma réseau Annexe 1 (`annexe1-schema-reseau.png`)
- [x] Annexes failles / cas d’usage (dans `sujet-bc01.md`)
- [ ] Slides Markdown complétées avec le sujet réel (Ministère de la Justice)
- [ ] PPTX + notes de révision générés dans `output/`
