# Fiche C3 — Analyser les écarts et rédiger le rapport d'audit

> **Compétence officielle (RNCP37173BC01) :** *« Analyser les écarts au regard des procédures définis au plan d'audit en rédigeant un rapport d'audit, afin de déterminer le plan d'action permettant de renforcer la sécurité des applications et du SI. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 3) (§ C, F, G), `chapitre-4` (§ A, B, C), `chapitre-5` (§ D, E, F), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ A, D).

---

## 1. L'analyse des écarts (*Gap Analysis*)

L'analyse des écarts compare **l'état observé** lors de l'audit à **l'état attendu** défini par les procédures internes et les référentiels retenus au plan d'audit :
- **Guides ANSSI** : Guide d'hygiène informatique (42 mesures), administration sécurisée, authentification/mots de passe, sécurisation des architectures ;
- **Normes** : **ISO/IEC 27001 / 27002** ;
- **Référentiels applicatifs** : **OWASP ASVS** / Top 10 ;
- **Exigences de certification** : fonctions de sécurité de la **cible de sécurité CSPN**.

### Grille d'évaluation des écarts (prête à l'emploi)

| ID | Exigence / Référentiel | État constaté (preuve) | Statut | Criticité de l'écart |
|---|---|---|---|---|
| EC-01 | ANSSI Hygiène — Authentification forte admin | Connexion admin par mot de passe simple sans MFA | **Non conforme** | Critique |
| EC-02 | OWASP ASVS V5 — Validation des entrées | Requêtes préparées sur 80 % des endpoints, 2 routes vulnérables SQLi | **Partiellement conforme** | Critique |
| EC-03 | ISO 27002 § 8.15 — Journalisation | Logs applicatifs présents, mais non centralisés ni protégés | **Partiellement conforme** | Élevée |
| EC-04 | ANSSI TLS — Chiffrement des flux | TLS 1.3 actif, HSTS configuré | **Conforme** | — |

**Intérêt de la corrélation ANSSI / ISO (`chapitre-3 § C & F`) :** elle justifie les constats **objectivement** (pas l'avis personnel de l'auditeur), mesure la maturité, offre un **langage commun** entre direction et techniciens, et prépare directement la certification.

---

## 2. Structure du rapport final d'audit (`chapitre-3 § G`, `chapitre-5 § E`)

Un rapport d'audit est un **outil de décision et de pilotage**, lisible par deux publics distincts : la **direction** (synthèse, risques, budget, priorités) et les **équipes techniques** (constats, preuves, correctifs).

### Plan type d'un rapport d'audit

1. **Page de garde & contrôle documentaire** : titre, organisation, date, version, classification (*Confidentiel*), auteurs, destinataires.
2. **Synthèse managériale (1–2 pages)** *(pour la direction)* :
   - Rappel rapide de l'objectif et du périmètre ;
   - Niveau de maturité / de risque global (indicateur visuel ou répartition des failles par criticité) ;
   - **Points positifs** (important pour la crédibilité et l'adhésion des équipes !) ;
   - **Top 3 à 5 des risques majeurs** et des actions prioritaires.
3. **Contexte, périmètre, méthodologie et limites** :
   - Rappels issus de la fiche de préparation (inclus / exclus, approche boîte noire/grise/blanche, dates, outils) ;
   - Limites rencontrées (ex. environnement de préprod, temps contraint, fonctionnalités non testées).
4. **Analyse des écarts par rapport aux référentiels** (tableau de conformité ANSSI / ISO 27001 / OWASP / CSPN).
5. **Catalogue détaillé des vulnérabilités** *(pour les équipes techniques)* — une fiche par constat.
6. **Synthèse des risques & Plan d'action priorisé** (lien direct vers C4).
7. **Annexes techniques** : cartographie réseau/applicative, liste des outils et versions, extraits de scans (Nessus, Burp, Trivy, Bandit), captures de preuves.

---

## 3. Modèle de fiche de vulnérabilité (`chapitre-5 § D`)

Chaque constat technique doit être formalisé de façon **homogène et exploitable** :

| Champ | Contenu attendu |
|---|---|
| **Identifiant & Titre** | ex. `VULN-01 — Injection SQL sur le formulaire d'authentification` |
| **Catégorie / Référentiel** | OWASP A03:2021 (Injection) · CWE-89 · Écart ANSSI / ASVS |
| **Actif / Périmètre touché** | Application web portail client — endpoint `POST /api/login` |
| **Gravité & Cotation** | **Critique** — CVSS v3.1 : 9.8 (ou Gravité 4 × Vraisemblance 4) |
| **Description factuelle** | Explication claire du défaut constaté |
| **Preuve technique (PoC)** | Requête HTTP, payload (`admin' --`), extrait de réponse / capture |
| **Scénario d'exploitation & Impact** | Contournement d'authentification → accès admin → exfiltration de la base clients (Confidentialité + Intégrité + notification CNIL 72 h) |
| **Cause racine** | Requête SQL construite par concaténation de chaîne |
| **Recommandation** | Utiliser des requêtes préparées (PDO / ORM) + validation stricte des entrées + test SAST en CI |

---

## 4. Points de vigilance pour l'oral

- **Toujours distinguer** clairement dans le rapport : **Constat** (fait prouvé) → **Risque** (impact métier) → **Recommandation** (action corrective).
- **Mentionner les points forts** : un audit qui ne liste que le négatif braque les équipes techniques.
- **Zéro jargon inutile dans la synthèse managériale** : la direction veut savoir *ce qu'elle risque* (arrêt d'activité, perte de contrats, amende RGPD, échec CSPN) et *combien de temps/ressources il faut pour corriger*.
