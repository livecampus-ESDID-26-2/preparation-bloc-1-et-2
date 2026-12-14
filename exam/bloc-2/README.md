# Bloc 2 — BC02 (Politique, référentiel, veille & formation)

## Format de restitution

Les slides sont le **support de ton oral devant le jury** (pas un document à lire seul). Tu présentes, tu argumentes ; le PowerPoint illustre.

| Élément | Consignes |
|---|---|
| **Public** | Jury RNCP (1 pédagogique + 2 professionnels externes) |
| **Support** | PowerPoint / Google Slides projeté pendant l’oral |
| **Durée orale** | **10 minutes** *(à confirmer selon consignes)* |
| **Posture** | Consultant / expert sécurité face au jury |
| **Compétences** | **C6 → C11** |

### Règles slides (oral 10 min)

- Environ **8 à 10 slides** (1 message clé par slide)
- 3 à 5 bullets courts — zéro pavé (le détail se dit à l’oral)
- Tu **commentes** devant le jury, tu ne récites pas les bullets
- Couvrir C6–C11 (dont **C11 RGAA**, souvent oublié)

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

## Notes oral

- Ce qu’il faut dire devant le jury
```

- `type: title` → slide de couverture
- `type: content` → slide classique (défaut)
- `## Notes oral` → note de révision dans `output/`
- Préfixe : `01-…md`, `02-…md`, …

## Générer le PowerPoint

```bash
cd exam
source .venv/bin/activate
python generate_pptx.py bloc-2
```

→ `output/MASIA-Antoine-soutenance-bloc-2.pptx` + `output/notes-revision-bloc-2.md`

## Checklist contenu exam

- [ ] Énoncé officiel BC02 dans `contenu/`
- [ ] Annexes (enquête, cartographie, audits…)
- [ ] Consignes (délais, barème, règles IA…)
- [ ] Slides Markdown complétées avec le sujet réel
- [ ] PPTX généré dans `output/` et importé dans Google Slides
