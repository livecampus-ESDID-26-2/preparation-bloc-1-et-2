# Guide NotebookLM — Révisions, QCM, Fiches & Podcasts (BC01 & BC02)

> **Notebook prêt à l'emploi :** [Ouvrir le notebook RNCP37173 (BC01 & BC02)](https://notebook.google.com/notebook/ff4fce81-5a87-4cfd-9163-880b47ea24c8)
> **Dossier à importer dans NotebookLM :** [`sources/`](sources/) (11 fichiers `.md` prêts à glisser-déposer d'un coup).

---

## 1. Pourquoi ces fichiers sont optimisés pour NotebookLM

D'après le fonctionnement officiel et les bonnes pratiques de **Google NotebookLM** :

- **Format Markdown (`.md`) plutôt que PDF :** NotebookLM lit nativement le `.md` sans artefact de mise en page, sans en-têtes/pieds de page répétitifs (qui perturbent les *Audio Overviews*) et avec des **citations exactes** basées sur les titres `# / ## / ###`.
- **Limites respectées avec une grande marge :** NotebookLM accepte jusqu'à **50 sources par carnet** en version gratuite (100 à 600 en version payante) et jusqu'à **500 000 mots / 200 Mo par source**. Nos 11 fichiers font entre **2 000 et 8 200 mots chacun** (~48 000 mots au total) : ni trop fragmentés, ni monolithiques.
- **Source #1 d'ancrage (`01_CONTEXTE_RNCP37173_ET_LEXIQUE.md`) :** place les compétences officielles et le lexique en tête pour que NotebookLM n'interprète jamais de travers les acronymes (*CSPN, CESTI, PASSI, EBIOS RM, STAD, RGAA, CRA*).
- **Mix théorie + cas réels :** combine les cours de référence, les fiches par compétence et les cas concrets (*MetalTech* et *MedVault*), ce qui permet à NotebookLM de générer des **QCM de mise en situation** et des **podcasts (Audio Overviews) vivants** plutôt que du par cœur.
- **Découpage thématique pour les cases à cocher :** tu peux cocher/décocher les sources dans le panneau de gauche de NotebookLM pour cibler précisément un bloc sans bruit.

---

## 2. Mise en place (2 minutes)

1. Ouvre [notebooklm.google.com](https://notebooklm.google.com) et clique sur **Créer un nouveau notebook**.
2. Nomme-le par exemple : `RNCP37173 — Préparation BC01 & BC02`.
3. Ouvre le dossier [`notebooklm/sources/`](sources/), sélectionne **les 11 fichiers `.md`** et glisse-les dans NotebookLM.
4. *(Ne pas importer ce fichier `README_NOTEBOOKLM.md` dans les sources.)*

---

## 3. Quelles sources cocher selon ton objectif

| Objectif de révision | Cases à cocher dans NotebookLM |
|---|---|
| **Réviser / QCM sur le BC01 uniquement** | `01`, `02`, `04`, `05`, `09` |
| **Réviser / QCM sur le BC02 uniquement** | `01`, `03`, `06`, `07`, `08`, `10` |
| **S'entraîner à l'oral / Jury** | `01`, `09`, `10`, `11` |
| **Vue complète & liens BC01 ↔ BC02** | Toutes (`01` à `11`) |

---

## 4. Prompts prêts à coller dans NotebookLM

### A. Générer un QCM niveau examen (mises en situation + pièges)
```text
En t'appuyant uniquement sur les sources cochées, génère un QCM de 15 questions de niveau Bac+5 (RNCP37173) avec 4 propositions (A, B, C, D) par question.
Règles :
- Au moins 8 questions doivent être des mini-mises en situation concrètes (audit, EBIOS RM, CSPN, PSSI, Security by Design, RGAA).
- Inclus des pièges classiques (ex. CSPN vs ISO 27001, certification vs qualification vs accréditation, CVSS vs EPSS, symptôme vs cause racine).
- Ne donne PAS les réponses tout de suite : affiche d'abord les 15 questions, puis donne le corrigé détaillé avec l'explication et la compétence (C1 à C11) associée à la toute fin.
```

### B. Générer une fiche de révision ultra-synthétique sur une compétence
```text
Crée une fiche de révision d'une page sur la compétence [ex: C5 — Préparation CSPN / C11 — RGAA] en structurant exactement en 4 parties :
1) Ce qu'il faut absolument retenir (5 points max)
2) Les mots-clés et normes exactes à citer
3) Les 3 pièges à éviter devant le jury
4) Un exemple concret prêt à raconter à l'oral.
```

### C. Instructions de focus pour l'**Audio Overview (Podcast)** en français
*(À coller dans « Personnaliser » avant de générer le résumé audio dans le panneau Studio)*

**Pour un podcast BC01 (cocher `01, 02, 04, 05, 09`) :**
```text
Fais un podcast en français dynamique entre deux experts cybersécurité qui préparent un candidat à l'épreuve BC01 (RNCP37173). Insiste sur le lien concret entre EBIOS RM (les 5 ateliers), l'audit technique, les causes racines et la préparation de la certification CSPN de l'ANSSI (en rappelant bien que la CSPN certifie un produit et non l'entreprise). Appuie-toi sur les exemples concrets MetalTech et MedVault.
```

**Pour un podcast BC02 (cocher `01, 03, 06, 07, 08, 10`) :**
```text
Fais un podcast en français pragmatique entre deux experts cybersécurité qui préparent un candidat à l'épreuve BC02 (RNCP37173). Explique comment relier les 3 données d'entrée (enquête collaborateurs, cartographie applicative, audits) pour bâtir une PSSI applicative, un référentiel Security by Design, une veille (CERT-FR, RGPD, NIS2, CRA), un plan de formation (ateliers Attack & Fix, Security Champions, Kirkpatrick) et les adaptations handicap RGAA 4.1.
```

### D. Simulation d'oral face au jury
```text
Joue le rôle d'un jury exigeant de 2 professionnels externes (un RSSI et un Architecte Sécurité) pour l'épreuve [BC01 / BC02].
Pose-moi UNE seule question à la fois, attends ma réponse, puis note-la sur 5 en me disant ce qui est bien, ce qui manque et la formulation idéale de niveau consultant avant de passer à la question suivante.
```
