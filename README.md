# Préparation BC01 & BC02 — Expert en sécurité des développements informatiques (RNCP37173)

Dossier complet de préparation aux deux premiers blocs de compétences du titre **RNCP37173** (niveau 7, Bac+5) :
- **BC01** : *Auditer la sécurité des applications d'un système d'information* (C1 → C5)
- **BC02** : *Mettre en place une politique de sécurisation des applications* (C6 → C11)

Dossier préparé dans le cadre du cursus **ESDI**, à partir de la **fiche officielle France Compétences RNCP37173** et des **cours de référence intégrés**.

---

## Comment utiliser ce dossier (ordre de lecture)

| # | Fichier / Dossier | Rôle |
|---|---|---|
| **IA** | [`CONTEXTE-IA.md`](CONTEXTE-IA.md) | **Fichier maître à donner à l'IA dès le début de l'épreuve** (règles, compétences C1–C11, pièges, projets réels) |
| **00** | [`00-titre-rncp-et-blocs-1-2.md`](00-titre-rncp-et-blocs-1-2.md) | Cadrage officiel du titre RNCP37173, énoncés des épreuves, détail des compétences C1–C11 et lien entre les blocs |
| **01** | [`01-fiches-BC01/`](01-fiches-BC01/) | **6 fiches de révision BC01** : synthèse EBIOS RM (5 ateliers) + C1 à C5 (plan d'audit, risques, rapport, plan d'action, CSPN) |
| **02** | [`02-fiches-BC02/`](02-fiches-BC02/) | **6 fiches de révision BC02** : C6 à C11 (politique applicative, référentiel dev sécu, veille, compétences, formation, RGAA) |
| **03** | [`03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md`](03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md) | **Cas pratique blanc BC01** complet (MedVault Sign → EBIOS RM → audit → plan d'action → préparation CSPN) |
| **04** | [`04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md`](04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md) | **Cas pratique blanc BC02** complet (suite MedVault : enquête, carto, audits → PSSI, référentiel, veille, formation, RGAA) |
| **05** | [`05-questions-jury.md`](05-questions-jury.md) | **Banque de questions probables du jury** (BC01, BC02, transversales) avec réponses courtes à relire la veille |
| **06** | [`06-templates/`](06-templates/) | **Modèles vierges prêts à remplir** ([BC01](06-templates/template-bc01-audit-ebios-cspn.md) et [BC02](06-templates/template-bc02-politique-formation.md)) |
| **07** | [`07-prompts-ia.md`](07-prompts-ia.md) | **Prompts IA prêts à l'emploi** (initialisation, extraction du sujet, remplissage guidé, **crash-test jury**, slides) |
| **08** | [`08-checklists-rendu.md`](08-checklists-rendu.md) | **Check-lists anti-oubli** avant rendu (vérification rapide C1–C5 et C6–C11) |
| **09** | [`09-banque-references.md`](09-banque-references.md) | **Antisèche de références exactes** : OWASP Top 10, lois/articles/délais, ISO 27002 § 8.25–8.31, SLA, exemples ❌/✅ |
| **10** | [`10-trame-soutenance.md`](10-trame-soutenance.md) | **Trame de soutenance orale** (plans 10–12 slides BC01 & BC02 + phrases de transition consultant) |
| **11** | [`11-lexique-technique.md`](11-lexique-technique.md) | **Lexique technique complet** (tous les mots clés, acronymes, normes, lois et outils avec définitions et exemples) |
| **12** | [`12-cours-de-reference/`](12-cours-de-reference/) | **Cours complets intégrés** (100 % autonome : Audit, EBIOS RM, Stratégie SI, Législation, Pratique DevSecOps/PHP/Pentest) |
| **PDF** | [`pdf/`](pdf/) | **Pack de 8 livrets PDF A4** mis en page pour réviser confortablement (générables via `scripts/build_pdfs.py`) |
| **NLM** | [`notebooklm/`](notebooklm/) | **Pack de 11 sources `.md` optimisées pour NotebookLM** ([guide & prompts](notebooklm/README_NOTEBOOKLM.md) + [sources](notebooklm/sources/)) |
| **NLM** | [`notebooklm/`](notebooklm/) | **Pack de 11 sources `.md` optimisées pour NotebookLM** ([guide & prompts](notebooklm/README_NOTEBOOKLM.md) + [sources](notebooklm/sources/)) |

---

## Mode opératoire Jour J (dossier + IA autorisés)

1. **T+0 min :** donner [`CONTEXTE-IA.md`](CONTEXTE-IA.md) à l'IA (Étape 1 de `07-prompts-ia.md`).
2. **T+5 min :** coller l'énoncé et lancer le prompt d'extraction (Étape 2) pour repérer les données clés et les pièges.
3. **T+15 min :** remplir le template correspondant dans [`06-templates/`](06-templates/) avec l'Étape 3 + les références exactes de [`09-banque-references.md`](09-banque-references.md).
4. **Fin d'épreuve (-15 min) :** passer le prompt **Crash-test Jury** (Étape 4) + la check-list [`08-checklists-rendu.md`](08-checklists-rendu.md) pour corriger tout oubli ou incohérence.
5. **Si oral :** structurer les slides avec [`10-trame-soutenance.md`](10-trame-soutenance.md) et relire [`05-questions-jury.md`](05-questions-jury.md).

---

## Détail des fiches par compétence

### Bloc 1 — Auditer la sécurité des applications d'un SI (`01-fiches-BC01/`)
- [`00-synthese-ebios-rm.md`](01-fiches-BC01/00-synthese-ebios-rm.md) — **EBIOS Risk Manager** (les 5 ateliers, échelles et grilles du cours MetalTech)
- [`01-C1-plan-d-audit.md`](01-fiches-BC01/01-C1-plan-d-audit.md) — **C1** : Définir un plan d'audit (étapes, périmètre, boîte noire/grise/blanche, fiche de préparation, check-list)
- [`02-C2-analyse-securite-et-risques.md`](01-fiches-BC01/02-C2-analyse-securite-et-risques.md) — **C2** : Conduire une analyse de sécurité et de risques (collecte, reco, outils, cotation, causes racines)
- [`03-C3-rapport-d-audit-et-ecarts.md`](01-fiches-BC01/03-C3-rapport-d-audit-et-ecarts.md) — **C3** : Analyser les écarts et rédiger le rapport d'audit (gap analysis ANSSI/ISO/OWASP, modèle de fiche vulnérabilité)
- [`04-C4-plan-d-action-remediation.md`](01-fiches-BC01/04-C4-plan-d-action-remediation.md) — **C4** : Établir un plan d'action (technique/organisationnel × correctif/préventif, interactions SI, priorisation)
- [`05-C5-preparation-certification-cspn.md`](01-fiches-BC01/05-C5-preparation-certification-cspn.md) — **C5** : Préparer la certification **CSPN ANSSI** (TOE, cible de sécurité, CESTI, distinction certification/qualification/accréditation, ISO 27001)

### Bloc 2 — Mettre en place une politique de sécurisation des applications (`02-fiches-BC02/`)
- [`01-C6-politique-securite-applicative.md`](02-fiches-BC02/01-C6-politique-securite-applicative.md) — **C6** : Définir une politique de sécurité applicative (PSSI, gouvernance, classification, SLA, PDCA)
- [`02-C7-referentiel-developpeur-securite.md`](02-fiches-BC02/02-C7-referentiel-developpeur-securite.md) — **C7** : Référentiel « Développeur Sécurité » (*Security by Design*, S-SDLC, STRIDE, SAST/SCA/DAST, frameworks sûrs)
- [`03-C8-veille-technique-reglementaire.md`](02-fiches-BC02/03-C8-veille-technique-reglementaire.md) — **C8** : Veille technique, juridique et réglementaire (CERT-FR, CVE/EPSS/KEV, RGPD, NIS2, CRA, LPM)
- [`04-C9-analyse-competences-equipes.md`](02-fiches-BC02/04-C9-analyse-competences-equipes.md) — **C9** : Analyser les compétences (exploitation d'enquête, croisement audits, matrice 0–3, groupes de niveau)
- [`05-C10-plan-formation-sensibilisation.md`](02-fiches-BC02/05-C10-plan-formation-sensibilisation.md) — **C10** : Plan de formation et sensibilisation (ateliers *Attack & Fix*, Security Champions, Kirkpatrick)
- [`06-C11-accessibilite-rgaa.md`](02-fiches-BC02/06-C11-accessibilite-rgaa.md) — **C11** : Adapter la formation au handicap (**RGAA 4.1**, WCAG, supports, vidéos, labs, quiz)

---

## Cours complets intégrés — Dossier 100 % autonome (`12-cours-de-reference/`)

Tout le contenu utile des cours a été intégré directement dans ce dossier pour que tu puisses travailler **sans avoir besoin d'aucun autre dossier** le jour de l'examen :

| Fichier intégré dans `12-cours-de-reference/` | Contenu complet | Compétences couvertes |
|---|---|---|
| [`01-methodologie-audit.md`](12-cours-de-reference/01-methodologie-audit.md) | Chapitres 0 à 5 : préparation, exécution, analyse/rapport, bonnes pratiques ANSSI, livrables, Nessus & Burp Suite | **C1, C2, C3, C4, C5, C10** |
| [`02-ebios-rm-metaltech.md`](12-cours-de-reference/02-ebios-rm-metaltech.md) | Étude de cas *MetalTech Solutions* et ateliers 1 à 4 **EBIOS RM** (cadrage, socle, sources, scénarios stratégiques et opérationnels) | **C2, C4, C5** |
| [`03-strategie-si-normes-pca-pra.md`](12-cours-de-reference/03-strategie-si-normes-pca-pra.md) | Gouvernance des données, ISO 38500 / RGPD / ISO 27001 / CCPA, intégration API/tiers, PCA/PRA, gestion des non-conformités (audit, revue de code, tests) | **C1, C3, C4, C5, C6, C7, C8** |
| [`04-remediation-et-legislation.md`](12-cours-de-reference/04-remediation-et-legislation.md) | Cadre législatif France (LPM, RGPD, NIS/NIS2, Code pénal), acteurs (ANSSI, CNIL), menaces, approche stratégique, crise et réponse à incident | **C4, C6, C8** |
| [`05-pratique-devsecops-php-pentest.md`](12-cours-de-reference/05-pratique-devsecops-php-pentest.md) | Rapport d'audit **Bandit** (SAST) & **Trivy** (SCA Docker), fiche développement sécurisé PHP (MVC, PDO, entités immutables) et rapport de pentest SQLi | **C2, C3, C4, C7, C10** |

**Notions complétées hors modules** *(absentes des cours mais exigées par la fiche RNCP37173)* : fonctionnement détaillé de la **CSPN** (TOE, cible de sécurité, CESTI), **Atelier 5 EBIOS RM**, **OWASP ASVS / SAMM**, **STRIDE**, **Cyber Resilience Act (CRA)**, matrice de compétences (**C9**), modèle de **Kirkpatrick** (**C10**) et **RGAA 4.1** (**C11**).

---

## Plan de révision express (si peu de temps avant les épreuves)

1. **Jour 1 (Cadrage & BC01)** : lire `00-titre-rncp-et-blocs-1-2.md` + toutes les fiches de `01-fiches-BC01/`.
2. **Jour 2 (Mise en pratique BC01)** : étudier `03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md` et mémoriser l'enchaînement *Plan d'audit → EBIOS 5 ateliers → Écarts/Rapport → Plan d'action 2×2 → Feuille de route CSPN*.
3. **Jour 3 (BC02)** : lire toutes les fiches de `02-fiches-BC02/` (insister sur **C9, C10 et C11 RGAA** qui ne viennent pas des modules).
4. **Jour 4 (Mise en pratique BC02)** : étudier `04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md` (bien retenir le lien *Enquête + Carto + Audits → C6 → C11*).
5. **Veille d'épreuve** : relire `05-questions-jury.md` à voix haute.
