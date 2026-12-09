# Template BC01 — Audit de sécurité, EBIOS RM & Préparation CSPN

> **Mode d'emploi :** duplique ce fichier, remplace tous les `[...]` par les données de ton sujet, puis passe la check-list `08-checklists-rendu.md`.

---

## 0. Contexte & Cadrage de la mission

- **Organisation :** `[Nom, secteur, taille, effectif]`
- **Produit / Application cible (TOE) :** `[Nom, version exacte, stack technique, exposition Internet/interne]`
- **Enjeu métier :** `[Pourquoi préparer la CSPN maintenant ? Exigence client, appel d'offres, conformité]`
- **Précision méthodologique :** la **CSPN** certifie **le produit `[Nom + version]`** (TOE évaluée par un CESTI agréé ANSSI), et non l'organisation globale (qui relève d'**ISO/IEC 27001**).

---

## 1. Plan d'audit (C1)

| Rubrique | Détail |
|---|---|
| **Commanditaire & Contact clé** | `[Direction / CTO / RSSI]` |
| **Objectifs de l'audit** | `[Évaluer la sécurité technique, qualifier les écarts ANSSI/OWASP/CSPN, produire un plan d'action]` |
| **Périmètre INCLUS** | `[URLs, API, dépôts de code, serveurs, conteneurs, environnement préprod/prod]` |
| **Périmètre EXCLUS** | `[Systèmes hors périmètre, tiers, DoS/DDoS, ingénierie sociale]` |
| **Approche & Méthodes** | `[Boîte noire / grise / blanche + revue de code / config / pentest]` |
| **Référentiels utilisés** | `[Guides ANSSI, OWASP ASVS/WSTG/Top 10, ISO 27001/27002, Cible de sécurité CSPN]` |
| **Outils prévus** | `[Nessus, Burp Suite / OWASP ZAP, Semgrep / Bandit / SonarQube, Trivy]` |
| **Moyens & Ressources** | `[Nombre d'auditeurs, profils, jours-homme]` |
| **Planning & Jalons** | `[Lancement → Collecte & EBIOS → Tests → Analyse & Rapport → Restitution]` |
| **Contraintes & Cadre juridique** | `[Plages horaires, convention d'audit signée / art. 323-1 Code pénal, RGPD / anonymisation, NDA, kill switch]` |

---

## 2. Analyse de risque EBIOS RM & Analyse technique (C2)

### 2.1 Atelier 1a — Valeurs Métier, Biens Supports et Événements Redoutés

| ID | Valeur Métier (VM) | Biens Supports (BS) | Événement Redouté (ER) | DICT | Gravité (1–4) | Justification |
|---|---|---|---|---|---|---|
| VM1 | `[...]` | `[...]` | `[...]` | `[D/I/C/T]` | `[1-4]` | `[Impact métier/financier/juridique]` |
| VM2 | `[...]` | `[...]` | `[...]` | `[D/I/C/T]` | `[1-4]` | `[...]` |
| VM3 | `[...]` | `[...]` | `[...]` | `[D/I/C/T]` | `[1-4]` | `[...]` |

### 2.2 Atelier 1b — Évaluation du socle de sécurité (ANSSI)

| Mesure d'hygiène (ANSSI) | Score (0–3) | État des lieux et preuves techniques |
|---|---|---|
| 1. Authentification & identités | `[0-3]` | `[...]` |
| 2. MCO / Mises à jour & dépendances | `[0-3]` | `[...]` |
| 3. Sauvegardes & continuité | `[0-3]` | `[...]` |
| 4. Accès privilégiés & segmentation | `[0-3]` | `[...]` |
| 5. Journalisation & supervision | `[0-3]` | `[...]` |

### 2.3 Atelier 2 — Sources de risque (SR / OV)

| ID | Source de Risque (SR) | Objectif Visé (OV) | Motivation (1–4) | Ressources (1–4) | Retenu ? |
|---|---|---|---|---|---|
| SR1 | `[ex. Cybercriminel opportuniste]` | `[...]` | `[1-4]` | `[1-4]` | Oui |
| SR2 | `[ex. Concurrent / Espion]` | `[...]` | `[1-4]` | `[1-4]` | `[Oui/Non]` |
| SR3 | `[ex. Interne malveillant / Erreur]` | `[...]` | `[1-4]` | `[1-4]` | `[Oui/Non]` |

### 2.4 Atelier 3 — Scénario stratégique principal

- **Titre du scénario :** `[...]`
- **SR / OV :** `[SRx → OVx (VMx, Gravité x/4)]`

| Étape | Description de l'action | Justification par le socle (Atelier 1b) |
|---|---|---|
| **L'Entrée (vecteur)** | `[...]` | `[Faille du socle qui rend l'entrée possible]` |
| **Le Chemin (propagation)** | `[...]` | `[...]` |
| **L'Impact (finalité)** | `[...]` | `[...]` |

### 2.5 Atelier 4 — Scénario opérationnel (Événements Élémentaires)

| Code EE | Phase | Actif support visé | Mode opératoire / Outil | Vulnérabilité du socle |
|---|---|---|---|---|
| EE.1 | CONNAÎTRE (Accès initial) | `[...]` | `[...]` | `[...]` |
| EE.2 | RENTRER (Latéralisation) | `[...]` | `[...]` | `[...]` |
| EE.3 | TROUVER (Élévation privilèges) | `[...]` | `[...]` | `[...]` |
| EE.4 | EXPLOITER (Action finale) | `[...]` | `[...]` | `[...]` |

- **Vraisemblance évaluée :** `[1 à 4]` — **Justification :** `[...]`

---

## 3. Rapport d'audit & Analyse des écarts (C3)

### 3.1 Synthèse managériale *(pour la direction)*
- **Verdict global :** `[Prêt / Non prêt pour la CSPN en l'état]`
- **Points positifs :** `[1 à 3 points forts relevés]`
- **Top 3 des risques majeurs :** `[...]`

### 3.2 Tableau des écarts aux référentiels

| ID | Référentiel (ANSSI / ISO / OWASP / CSPN) | Exigence | État constaté (preuve) | Statut | Criticité |
|---|---|---|---|---|---|
| EC-01 | `[...]` | `[...]` | `[...]` | Non conforme | Critique |
| EC-02 | `[...]` | `[...]` | `[...]` | Partiellement conforme | Élevée |
| EC-03 | `[...]` | `[...]` | `[...]` | Conforme | — |

### 3.3 Fiches de vulnérabilités détaillées *(à dupliquer par faille majeure)*

- **ID & Titre :** `VULN-01 — [...]`
- **Catégorie :** `[OWASP AXX:2021 · CWE-XXX]`
- **Actif concerné :** `[URL / composant / version]`
- **Cotation :** `[Critique/Élevée/Moyenne]` — **CVSS :** `[X.X]` — **Exposition :** `[Internet / Interne]`
- **Preuve technique (PoC) :** `[...]`
- **Impact métier (DICT) :** `[...]`
- **Cause racine :** `[Pourquoi cette faille existe techniquement ET organisationnellement]`
- **Recommandation :** `[Action concrète]`

---

## 4. Plan d'action correctif et préventif (C4 — Atelier 5 EBIOS RM)

| ID | Lien | Action (incluant interactions SI) | Nature | Priorité / Délai | Responsable | KPI de validation |
|---|---|---|---|---|---|---|
| ACT-01 | VULN-01 | `[...]` | Tech. / Corr. | P1 — J+7 | `[...]` | `[Contre-audit / test vert]` |
| ACT-02 | EC-01 | `[...]` | Tech. / Prév. | P2 — M+1 | `[...]` | `[...]` |
| ACT-03 | `[...]` | `[...]` | Org. / Corr. | P1 — J+15 | `[...]` | `[...]` |
| ACT-04 | `[...]` | `[...]` | Org. / Prév. | P3 — M+3 | `[...]` | `[...]` |

- **Risque résiduel après P1–P2 :** `[Nouvelle vraisemblance / gravité → acceptation formalisée par la direction]`

---

## 5. Préparation à la certification CSPN (C5)

### 5.1 Ébauche de Cible de Sécurité (*Security Target*)
- **TOE :** `[Nom + version exacte]`
- **Biens sensibles :** `[Issus d'EBIOS Atelier 1]`
- **Menaces couvertes :** `[Issues d'EBIOS Ateliers 2–4]`
- **Hypothèses d'environnement :** `[...]`
- **Fonctions de sécurité évaluées par le CESTI :** `[Auth, contrôle d'accès, crypto, journalisation…]`

### 5.2 Feuille de route vers le certificat CSPN

| Phase | Horizon | Activités | Livrable |
|---|---|---|---|
| 1. Remédiation P1–P2 | `[M1–M2]` | Corrections + contre-audit interne | Version candidate |
| 2. Documentation CSPN | `[M3–M4]` | Finalisation Cible de sécurité + guides admin/install | Dossier CSPN |
| 3. Audit à blanc (PASSI) | `[M5]` | Pré-évaluation boîte grise + code | PV audit à blanc vierge |
| 4. Évaluation CESTI | `[M6–M8]` | Dépôt ANSSI + évaluation CESTI (~25 j/h) | Rapport CESTI |
| 5. Certification & Maintien | `[M9+]` | Certificat ANSSI + processus MCO/veille | Certificat CSPN |
