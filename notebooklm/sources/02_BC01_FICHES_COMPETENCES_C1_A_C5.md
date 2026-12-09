# SOURCE 02 — Fiches de révision BC01 : Auditer la sécurité des applications d'un SI (C1 à C5)

---

# Fiche Transverse BC01 — EBIOS Risk Manager (Les 5 ateliers)

> **Sources de cours utilisées :** `12-cours-de-reference/02-ebios-rm-metaltech.md` (cas **MetalTech Solutions**, ateliers 1 à 4).  
> **Complément hors cours :** Atelier 5 (Traitement du risque), absent du module mais indispensable pour la compétence C4 et la CSPN.

---

## Pourquoi EBIOS RM est au cœur du BC01

L'épreuve du BC01 porte sur une organisation qui prépare une **certification CSPN de l'ANSSI** en s'appuyant sur une **méthodologie d'analyse de risque**. En France, **EBIOS Risk Manager** (publiée par l'ANSSI) est la méthode de référence. Elle sert directement à alimenter la **cible de sécurité** de la CSPN (biens sensibles, menaces, hypothèses, objectifs de sécurité).

---

## Vue d'ensemble des 5 ateliers

| Atelier | Nom | Question posée | Livrables clés |
|---|---|---|---|
| **1** | Cadrage et socle de sécurité | Que protège-t-on et sur quelles bases ? | Périmètre, **Valeurs Métier (VM)**, **Biens Supports (BS)**, **Événements Redoutés (ER)** + Gravité (1–4), **Socle de sécurité** (écarts ANSSI) |
| **2** | Sources de risque | Qui peut nous attaquer et dans quel but ? | Couples **Source de Risque (SR) / Objectif Visé (OV)** cotés en Motivation (1–4) et Ressources (1–4) |
| **3** | Scénarios stratégiques | Par quel chemin de haut niveau passent-ils ? | Cartographie de l'écosystème, **chemins d'attaque** (*Entrée → Chemin → Impact*) justifiés par le socle |
| **4** | Scénarios opérationnels | Concrètement, comment font-ils techniquement ? | **Événements élémentaires (EE)** en 4 phases (*Connaître → Rentrer → Trouver → Exploiter*), actifs supports, modes opératoires, vraisemblance (1–4) |
| **5** | Traitement du risque | Comment réduire les risques à un niveau acceptable ? | **Matrice des risques** (Gravité × Vraisemblance), **plan de traitement** (mesures techniques + organisationnelles), **risques résiduels** acceptés |

---

## Détail des ateliers (vocabulaire et grilles du cours)

### Atelier 1 — Cadrage et socle de sécurité
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 1))*

- **Valeur Métier (VM)** : ce que l'organisation produit ou détient et dont la perte la met en danger (processus, information, savoir-faire). *Ex. MetalTech : ligne de production, plans CAO/DAO, système logistique.*
- **Bien Support (BS)** : composant technique ou organisationnel sur lequel repose la VM (serveur, application, base de données, API, automate).
- **Événement Redouté (ER)** : atteinte à une VM sur les critères **DICT** (Disponibilité, Intégrité, Confidentialité, Traçabilité) et ses conséquences métier.
- **Échelle de gravité (1 à 4)** :
  - **1 (Négligeable)** : impact mineur, absorbable sans perturbation notable.
  - **2 (Limitée)** : perturbation locale, coût maîtrisable, pas d'atteinte durable.
  - **3 (Importante)** : forte perturbation métier, pénalités financières, atteinte à l'image ou non-conformité réglementaire.
  - **4 (Critique)** : menace la survie de l'organisation, arrêt prolongé, sécurité des personnes en jeu, perte de clients majeurs.
- **Socle de sécurité (Atelier 1b)** : évaluation de l'application des règles d'hygiène de base (ex. Guide d'hygiène ANSSI : authentification, MCO, sauvegardes, accès privilégiés) notée de **0 à 3** avec **preuves techniques**. Les faiblesses du socle justifient obligatoirement les attaques des ateliers 3 et 4.

### Atelier 2 — Sources de risque
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 2))*

Catalogue des 4 profils types vus en cours :
- **L'Opportuniste** : cybercriminel de masse (ransomware, vol de données pour revente).
- **L'Espion** : concurrent ou État étranger (vol de propriété intellectuelle, plans, secrets).
- **Le Vengeur** : employé ou ex-employé mécontent (sabotage, fuite interne).
- **L'Idéologue** : hacktiviste / militant (défiguration, déni de service, atteinte à l'image).

**Échelles de cotation (1 à 4) :**
- **Motivation** : 1 Faible (abandonne au premier obstacle) · 2 Modérée (quelques jours) · 3 Forte (intérêt stratégique, persévérant) · 4 Très forte (enjeu vital/étatique, ne s'arrête pas).
- **Ressources** : 1 Individu (script kiddie) · 2 Petit groupe · 3 Organisation (groupe cybercriminel / concurrent) · 4 État / Nation (0-day, moyens illimités).

### Atelier 3 — Scénarios stratégiques
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 3))*

On raconte le « film » de l'attaque en **3 temps**, en s'appuyant sur l'écosystème (prestataires, fournisseurs, partenaires) :
1. **L'Entrée (vecteur)** : comment l'attaquant fait son premier pas dans l'organisation ou son écosystème.
2. **Le Chemin (propagation)** : comment il progresse jusqu'à la cible.
3. **L'Impact (finalité)** : ce qu'il fait concrètement pour atteindre son OV.

**Règle d'or :** chaque étape doit être **justifiée par une faille relevée dans le socle** (Atelier 1b).

### Atelier 4 — Scénarios opérationnels
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 4))*

On découpe le scénario stratégique en **Événements Élémentaires (EE.1, EE.2…)** selon les **4 étapes** :
1. **CONNAÎTRE (Accès initial)** : phishing, faille web exposée, accès distant non sécurisé, clé USB.
2. **RENTRER (Reconnaissance & latéralisation)** : scan réseau, pivot entre machines, absence de segmentation.
3. **TROUVER (Élévation de privilèges)** : vol de mot de passe en clair, composant obsolète non patché, droits excessifs.
4. **EXPLOITER (Action finale)** : chiffrement (ransomware), exfiltration de base de données, sabotage.

On cote ensuite la **vraisemblance (1 à 4)** : 1 Minimale · 2 Significative · 3 Élevée · 4 Maximale.

### Atelier 5 — Traitement du risque *(complément)*

1. **Cartographier les risques** dans une matrice **Gravité (1–4) × Vraisemblance (1–4)**.
2. **Choisir une stratégie** par risque : **Réduire** (mesures), **Éviter** (supprimer l'activité/exposition), **Transférer** (assurance, sous-traitance), **Accepter** (risque résiduel formalisé par la direction).
3. **Construire le PACS** (Plan d'Amélioration Continue de la Sécurité) : mesures techniques + organisationnelles, responsables, délais, indicateurs.
4. **Réévaluer le risque résiduel** après mesures.

---

## Rappel express pour l'oral

- **Pourquoi EBIOS RM plutôt qu'ISO 27005 ?** EBIOS RM est la méthode officielle de l'ANSSI, centrée sur les **attaquants et l'écosystème**, parfaitement compatible avec **ISO 27005** (qui est un cadre générique, sans ateliers imposés) et idéale pour préparer une **CSPN**.
- **Erreur à éviter :** ne pas confondre **valeur métier** (ex. données clients, facturation) et **bien support** (ex. serveur PostgreSQL, API REST).

---

# Fiche C1 — Définir un plan d'audit

> **Compétence officielle (RNCP37173BC01) :** *« Définir un plan d'audit adapté en termes de moyens, ressources, organisation et contraintes réglementaires, par l'application d'une méthodologie d'audit, afin de déterminer précisément les failles et non conformités des applications d'un système d'information. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ A à I), `chapitre-5` (§ A, B, C, H), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ A).

---

## 1. Définition et différence avec un simple scan

Un **audit technique de sécurité** est une **évaluation approfondie, structurée, encadrée et documentée** des mécanismes techniques de protection d'un SI. Il se distingue d'un simple scan automatisé : le scan liste des failles potentielles brutes (avec faux positifs), tandis que l'audit **qualifie l'exploitabilité**, **contextualise le risque métier**, évalue l'efficacité des contrôles et débouche sur des **recommandations priorisées**.

---

## 2. Les 5 étapes clés d'un audit (`chapitre-1 § E`)

1. **Préparation et cadrage** : objectifs, périmètre, méthodes, contraintes, planning, validation formelle.
2. **Collecte d'informations** : architecture, technologies, flux, documentation, entretiens.
3. **Analyse et tests techniques** : identification des vulnérabilités et mesure de l'exploitabilité.
4. **Analyse des résultats** : qualification, évaluation des risques et impacts, corrélation ANSSI/ISO.
5. **Rapport et restitution** : rapport détaillé + restitution adaptée aux parties prenantes (direction vs techniciens).

---

## 3. Types d'audits et approches méthodologiques

### Selon le commanditaire et l'objectif (`chapitre-1 § B`)
- **Audit interne** : équipes internes (bonne connaissance du SI, régulier, moins cher ; limite : manque d'indépendance).
- **Audit externe** : prestataire indépendant, idéalement qualifié **PASSI** par l'ANSSI (regard neuf, impartial, crédible auprès de tiers ; limite : coût, ponctuel).
- **Audit de conformité** : vérifie le respect d'exigences précises (ISO 27001, RGPD, NIS2, cible de sécurité CSPN).

### Approches de connaissance (`chapitre-1 § G`)

| Approche | Connaissance préalable | Objectif | Limites |
|---|---|---|---|
| **Boîte noire** | Aucune | Simuler un attaquant externe réel | Couverture partielle, temps perdu en reconnaissance |
| **Boîte grise** | Partielle (comptes, schéma global) | Simuler un utilisateur authentifié / bon compromis réalisme-profondeur | Moins exhaustive que la boîte blanche |
| **Boîte blanche** | Complète (architecture, configs, code source) | Exhaustivité maximale (revue de code/config, failles logiques) | Ne reflète pas un attaquant externe, plus coûteuse |

### Méthodes complémentaires (`chapitre-1 § G`)
- Revue de configuration des systèmes et équipements réseau ;
- Analyse de code source ou de composants applicatifs (SAST / revue manuelle) ;
- Tests d'intrusion ciblés (pentest) ;
- Analyse des journaux et mécanismes de traçabilité.

---

## 4. Contenu obligatoire d'une fiche de préparation / plan d'audit (`chapitre-5 § A`)

Structure prête à recopier le jour de l'épreuve :

1. **Informations générales** : organisation, date, auditeur/prestataire, contact principal.
2. **Contexte** : motif (préventif, réglementaire, incident, **préparation CSPN**), enjeux, contraintes.
3. **Objectifs** : évaluer la maturité, identifier les vulnérabilités exploitables, mesurer les écarts au référentiel, produire des recommandations priorisées.
4. **Périmètre** *(critique techniquement et juridiquement — validé par écrit)* :
   - **Inclus** : applications, API, serveurs, réseau, environnements (prod / préprod / recette).
   - **Exclus** : systèmes explicitement hors périmètre (tiers, hébergeurs non autorisés, prod critique si tests en préprod).
5. **Méthodes et outils retenus** : boîte noire/grise/blanche, techniques autorisées, outils (**Nessus** pour l'infra/systèmes, **Burp Suite** / **OWASP ZAP** pour le web, **Bandit/Semgrep/SonarQube** pour le code, **Trivy** pour les conteneurs).
6. **Contraintes et règles d'engagement** : plages horaires autorisées, interdictions (DoS, exploitation destructive, compromission durable), procédure d'arrêt d'urgence (*kill switch*).
7. **Moyens, ressources et planification** : jours-homme, profils, calendrier réaliste, jalons de suivi.
8. **Contraintes réglementaires et juridiques** : autorisation écrite (Code pénal art. 323-1 STAD), confidentialité (NDA), protection des données personnelles manipulées (**RGPD**), **NIS2** si applicable.
9. **Communication et validation** : réunion de lancement, points de suivi, restitution finale, **signatures**.

---

## 5. Check-list de pré-audit (`chapitre-5 § B`)

Avant de lancer le moindre test :
- [ ] Périmètre formellement signé (convention d'audit / lettre d'autorisation)
- [ ] Accès techniques et comptes de test disponibles (si boîte grise/blanche)
- [ ] Documentation technique reçue (architecture, flux, inventaire)
- [ ] Équipes techniques et contact d'urgence disponibles
- [ ] Plages horaires et IP sources des auditeurs validées (pour éviter un faux positif SOC/WAF)

---

## 6. Référentiels d'audit à citer devant le jury

- **PASSI** (ANSSI) : référentiel des prestataires d'audit (5 portées : architecture, configuration, code source, tests d'intrusion, organisationnel/physique).
- **OWASP WSTG** (*Web Security Testing Guide*) : méthodologie de test d'applications web.
- **OWASP ASVS** (*Application Security Verification Standard*) : liste d'exigences vérifiables par niveaux (L1, L2, L3).
- **ISO 19011** : lignes directrices pour l'audit des systèmes de management.

---

# Fiche C2 — Conduire une analyse de sécurité et d'analyse de risques

> **Compétence officielle (RNCP37173BC01) :** *« Conduire une analyse de sécurité de l'information et des données des applications d'un système d'information, en s'appuyant sur un plan d'audit, afin d'identifier les risques et menaces et d'en dégager les causes. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 2) (§ A à F), `chapitre-3` (§ A, B), `chapitre-5` (§ H), `12-cours-de-reference/02-ebios-rm-metaltech.md`, `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Rapport Trivy/Bandit), `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Pentest SQLi), `09-banque-references.md`.

---

## 1. Les deux volets de C2

Pour valider C2, il faut articuler **deux démarches complémentaires** :
1. **L'analyse de risque** (vue métier & menaces : **EBIOS RM**, voir `00-synthese-ebios-rm.md`) : qu'est-ce qui est critique, qui attaque, par quel scénario, avec quelle gravité et quelle vraisemblance ?
2. **L'exécution de l'audit technique** (vue terrain & vulnérabilités) : collecte, reconnaissance, cartographie, scan, tests d'exploitation contrôlés, recherche des causes racines.

---

## 2. Exécution de l'audit technique (`chapitre-2`)

### A. Collecte d'informations et reconnaissance
- **Collecte** : documentation d'architecture, entretiens équipes, revue des configurations, observation des services exposés.
- **Reconnaissance passive** : sans interaction directe avec la cible (OSINT, DNS, certificats, infos publiques). Aucun impact, faible risque de détection, mais vision partielle.
- **Reconnaissance active** : interaction directe (requêtes réseau, scan de ports Nmap, bannières, versions). Précise mais intrusive → **strictement dans le périmètre autorisé**.

### B. Cartographie du réseau et des systèmes
Représenter de façon intelligible : équipements réseau (routeurs, pare-feu, switchs), serveurs et services, relations entre composants, flux internes/externes, **points d'exposition Internet**. Elle sert de preuve et de support de communication dans le rapport.

### C. Analyse des vulnérabilités et outils
Familles de vulnérabilités (`chapitre-2 § D`) :
- Erreurs ou insuffisances de configuration ;
- Logiciels / composants obsolètes ou non corrigés ;
- Mécanismes d'authentification faibles ;
- Contrôles d'accès mal implémentés (IDOR, élévation de privilèges) ;
- Failles applicatives (**OWASP Top 10** : injections SQL/XSS, Broken Access Control, Cryptographic Failures, SSRF, Security Misconfiguration…).

**Outils vus dans les cours de référence :**

| Type d'analyse | Outil | Usage précis (issu des cours/projets) |
|---|---|---|
| Scan d'infrastructure | **Nessus** | Vulnérabilités connues OS/services, versions obsolètes, configurations (`Méthodologie-Audit ch.5`) |
| Audit applicatif web / DAST | **Burp Suite** / **OWASP ZAP** | Interception HTTP(S), injections, authentification, sessions, logique métier (`Méthodologie-Audit ch.5`) |
| Analyse statique / SAST | **Bandit** (Python), **SonarQube**, **Semgrep** | Lecture du code source sans exécution (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |
| Analyse dépendances & conteneurs / SCA | **Trivy** | CVE dans les images Docker et librairies (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |
| Exploitation manuelle ciblée | Tests manuels (ex. SQLi `admin' --`) | Confirmation d'exploitabilité (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |

### D. Tests d'exploitation contrôlés (`chapitre-2 § E`)
- **Objectif :** confirmer qu'une vulnérabilité théorique est **réellement exploitable** et mesurer son impact **DICT** (Disponibilité, Intégrité, Confidentialité, Traçabilité).
- **Règles strictes :** respect du périmètre, **aucune dégradation**, **aucune compromission durable**. On prouve le risque (PoC), on ne détruit rien.

---

## 3. Qualification, cotation et recherche des causes racines (`chapitre-3 § A–B`)

### Priorisation des risques
Critères du cours (`chapitre-3 § B`) :
1. Criticité des actifs concernés (valeurs métier / biens supports) ;
2. Impact potentiel sur la **Confidentialité, Intégrité, Disponibilité** ;
3. Facilité d'exploitation (score **CVSS** 0–10 + probabilité **EPSS** / catalogue **CISA KEV**) ;
4. Niveau d'exposition (Internet vs réseau interne isolé) ;
5. Conséquences métiers, juridiques (RGPD, NIS2) ou financières.

> **Exemple concret tiré de mes projets (`09-banque-references.md`) :** une CVE CVSS 9.8 sur une base MariaDB isolée en réseau interne `backend` est moins urgente qu'une CVE CVSS 7.5 sur un frontal web exposé sur Internet.

### Dégager les causes racines (exigence explicite de C2)
Le jury vérifie que tu ne t'arrêtes pas au **symptôme**. Toujours relier chaque faille à sa **cause profonde** (méthode des *5 pourquoi*) :

| Constat (symptôme technique) | Cause racine (technique / organisationnelle) |
|---|---|
| Injection SQL sur `/login` (`admin' --`) | Concaténation SQL sans requêtes préparées + absence de revue de code et de SAST dans la CI |
| 96 CVE critiques dans les images Docker (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) | Images de base non mises à jour + absence de processus MCO et de scan Trivy bloquant en CI |
| Accès libre aux automates Siemens S7 (`MetalTech`) | Absence de segmentation IT/OT (VLAN unique) + gouvernance sécurité inexistante |
| Mots de passe faibles / partagés sur Post-it (`MetalTech`) | Absence de politique de mots de passe (ANSSI) et de sensibilisation des équipes |

---

## 4. Documentation des constatations (`chapitre-2 § F`)

Chaque constat doit être :
- **Clair, précis et factuel** ;
- Appuyé par des **preuves techniques** (requête/réponse HTTP, capture, extrait de log ou de code) ;
- **Localisé** dans le périmètre audité (URL, composant, version) ;
- Associé à un **niveau de gravité** et à un **scénario d'exploitation** (lien avec d'autres vulnérabilités pour former une chaîne d'attaque).

---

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

---

# Fiche C4 — Établir un plan d'action correctif et préventif

> **Compétence officielle (RNCP37173BC01) :** *« Établir un plan d'action comportant les mesures de sécurité techniques et organisationnelles correctives et préventives, afin de corriger les non conformités et remédier aux failles de sécurité des applications et de leurs interactions avec le système d'information. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 3) (§ D, E, F), `chapitre-4` (§ B), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ D), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 6) & `7`, `09-banque-references.md` (Matrice SLA).

---

## 1. Qualités d'une bonne recommandation (`Méthodologie-Audit ch.3 § D–E`)

Une recommandation n'est pas un vœu pieux théorique. Elle doit être :
- **Claire et compréhensible** par l'équipe qui va la mettre en œuvre ;
- **Directement liée à un constat** (traçabilité `VULN-XX` / `EC-XX` → `ACT-XX`) ;
- **Priorisée** selon le niveau de risque ;
- **Réaliste et proportionnée** aux contraintes (budget, disponibilité, legacy) ;
- **Planifiée dans le temps** avec un responsable et un critère de validation.

---

## 2. Les 4 cases obligatoires du plan d'action

L'énoncé de C4 exige explicitement **deux axes croisés** : **Technique vs Organisationnel** et **Correctif vs Préventif**.

| | **Mesures correctives** *(réparer l'existant)* | **Mesures préventives** *(éviter que ça revienne)* |
|---|---|---|
| **Techniques** | • Corriger les vulnérabilités applicatives (requêtes préparées, encodage XSS, contrôle d'accès)<br>• Mettre à jour / patcher les composants et images Docker vulnérables<br>• Durcir les configurations (TLS, en-têtes HTTP, désactivation de services inutiles)<br>• Rotation des secrets et invalidation des sessions | • Intégrer **SAST / SCA / DAST** dans la CI/CD avec seuils bloquants<br>• Déployer **MFA**, bastion d'administration, gestionnaire de secrets<br>• **Segmentation réseau** (principe de défense en profondeur, cloisonnement DMZ / applicatif / BDD)<br>• Journalisation centralisée et supervision (SIEM / monitoring) |
| **Organisationnelles** | • Revue immédiate des droits et révocation des comptes orphelins/privilégiés excessifs<br>• Formaliser la procédure de gestion de crise / réponse à incident<br>• Notification réglementaire si violation avérée (CNIL 72 h) | • Mettre en place une **PSSI** et un **référentiel développeur sécurité** *(lien BC02)*<br>• Instaurer la **revue de code obligatoire** par les pairs<br>• Mettre en place un **plan de formation** et une **veille vulnérabilités** *(lien BC02)*<br>• Planifier des audits et tests de reprise (PCA/PRA) réguliers |

---

## 3. Prendre en compte les interactions avec le SI

L'énoncé précise : *« des applications **et de leurs interactions avec le système d'information** »*. Penser systématiquement à :
- **Authentification / annuaire** : SSO, LDAP, Active Directory, OAuth2/OIDC (compromettre un compte applicatif ne doit pas ouvrir le SI) ;
- **Bases de données** : compte applicatif au **moindre privilège** (jamais `root`/`sa`), chiffrement des flux ;
- **API et tiers** (`Stratégie-SI ch.5`) : authentification des API, validation des payloads entrants, cloisonnement des flux ETL / partenaires ;
- **Réseau et hébergement** : WAF, pare-feu, cloisonnement environnement prod / préprod / dev, sauvegardes déconnectées (règle 3-2-1).

---

## 4. Priorisation et séquencement dans le temps

On s'appuie sur la **matrice de risque** (Gravité × Vraisemblance, ou CVSS × Exposition × Exploitabilité) :

| Horizon | Priorité | Type d'actions | Exemples |
|---|---|---|---|
| **Immédiat (0–15 jours)** | **P1 — Critique / Quick wins** | Mesures à fort impact et mise en œuvre rapide | Patch critique exposé Internet, correction SQLi, révocation comptes admin inutiles, activation MFA admin |
| **Court terme (1–3 mois)** | **P2 — Élevée** | Corrections structurantes et socle d'hygiène ANSSI | Durcissement configurations, centralisation des logs, montée de versions, SAST/SCA en CI |
| **Moyen terme (3–6 mois)** | **P3 — Modérée** | Architecture, gouvernance et prévention | Refonte segmentation réseau, PSSI applicative, référentiel développeur, plan de formation |
| **Long terme (6–12 mois)** | **P4 — Amélioration continue** | Maturité et certification | Audit à blanc, passage **CSPN / ISO 27001**, exercices de crise, revues périodiques |

---

## 5. Modèle de tableau de plan d'action (prêt pour le cas pratique)

| ID | Lien constat | Action | Nature | Priorité / Délai | Responsable | Indicateur de vérification (KPI) |
|---|---|---|---|---|---|---|
| ACT-01 | VULN-01 | Passer en requêtes préparées PDO sur `/api/login` | Tech. / Corr. | P1 — J+7 | Lead Dev | Contre-audit Burp négatif + test unitaire SQLi vert |
| ACT-02 | VULN-02 | Activer MFA sur tous les accès admin | Tech. / Prév. | P1 — J+15 | Admin Sys / RSSI | 100 % des comptes admin avec MFA actif |
| ACT-03 | EC-02 | Ajouter Semgrep + Trivy en étape bloquante CI | Tech. / Prév. | P2 — M+1 | DevSecOps | 0 vulnérabilité critique/haute mergée sur `main` |
| ACT-04 | EC-05 | Former les devs à l'OWASP Top 10 | Org. / Prév. | P3 — M+3 | RSSI / RH | > 90 % des devs formés, baisse des alertes SAST |

---

## 6. Boucle de suivi (`Stratégie-SI ch.7 § D`)

Un plan d'action n'est fini que lorsqu'il est **vérifié** :
1. **Identification** (audit, revue de code, tests) ;
2. **Analyse et hiérarchisation** ;
3. **Mise en œuvre des actions correctives** ;
4. **Contre-audit / tests de validation** (prouver que la faille est bien fermée sans régression) + **mesure du risque résiduel** (Atelier 5 EBIOS RM).

---

# Fiche C5 — Préparer l'entreprise à la certification (CSPN ANSSI & ISO 27001)

> **Compétence officielle (RNCP37173BC01) :** *« Préparer l'entreprise à la certification en sécurité de l'information, par une démarche d'accréditation à partir d'une norme de certification, afin de rassurer les clients et les partenaires. »*  
> **Épreuve BC01 :** *« Étude de cas portant sur une organisation qui souhaite se préparer à la **certification CSPN de l'ANSSI** en s'appuyant sur une méthodologie d'analyse de risque… »*
>
> **Sources de cours :** `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 2) (§ C ISO 27001), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ C, D), `chapitre-3` (§ F), `chapitre-4` (§ A).  
> **Complément indispensable (absent des modules) :** fonctionnement précis de la **CSPN**, du **CESTI** et de la **cible de sécurité** (source : ANSSI).

---

## 1. Ne jamais confondre les 3 termes (piège classique du jury)

| Terme | Définition | Exemple concret |
|---|---|---|
| **Certification** | Un organisme tiers indépendant atteste qu'un **produit** ou un **système de management** répond aux exigences d'un référentiel. | **CSPN** (produit), **Critères Communs** (produit), **ISO/IEC 27001** (SMSI d'une organisation) |
| **Qualification** | Recommandation officielle de l'**ANSSI** attestant de la robustesse d'un produit ou de la compétence d'un prestataire de services. | **PASSI** (audit), **PRIS** (réponse incident), **SecNumCloud** (cloud) |
| **Accréditation** | Reconnaissance formelle de la compétence et de l'impartialité de **l'organisme évaluateur lui-même** (en France par le **COFRAC**). | Le COFRAC accrédite un organisme certificateur ISO 27001 ; l'ANSSI agrée un **CESTI** pour la CSPN |

---

## 2. Tout savoir sur la CSPN (Certification de Sécurité de Premier Niveau)

### Qu'est-ce que c'est ?
- Certification française délivrée par l'**ANSSI** pour un **produit de sécurité ou un produit IT** (logiciel, application, pare-feu, boîtier, composant cryptographique…).
- **Alternative agile aux Critères Communs** (ISO/IEC 15408, niveaux EAL1–EAL7) : plus rapide et moins coûteuse, réalisée **en temps et effort contraints** (environ **25 jours-homme** d'évaluation, pouvant être majorés pour la cryptographie).
- L'évaluation est conduite par un laboratoire indépendant agréé par l'ANSSI : un **CESTI** (*Centre d'Évaluation de la Sécurité des Technologies de l'Information*).

### Comment se déroule une évaluation CSPN ?
1. **Définition de la TOE (*Target of Evaluation*)** : version exacte du produit, périmètre fonctionnel, environnement d'exécution.
2. **Rédaction de la Cible de Sécurité (*Security Target*)** par le commanditaire (avec l'aide de l'expert sécurité) :
   - Description du produit et de son environnement ;
   - **Biens sensibles** à protéger ;
   - **Menaces** identifiées (directement issues de l'analyse **EBIOS RM** !) ;
   - **Hypothèses** sur l'environnement d'exploitation (ex. administrateur de confiance, réseau cloisonné) ;
   - **Fonctions de sécurité** implémentées pour contrer les menaces (authentification, chiffrement, contrôle d'accès, journalisation…).
3. **Évaluation par le CESTI** :
   - Vérification de conformité entre le produit livré, sa documentation et la cible de sécurité ;
   - **Tests d'intrusion / recherche de vulnérabilités** en boîte noire ou grise dans le temps imparti (évaluation de la résistance à un attaquant de niveau basique/modéré) ;
   - Contrôle cryptographique si applicable (aligné sur le RGS / guides ANSSI).
4. **Rapport d'évaluation → Décision de l'ANSSI** : délivrance (ou refus) du **certificat CSPN**, publié au catalogue de l'ANSSI.
5. **Maintien** : toute mise à jour majeure peut nécessiter une réévaluation ou un suivi de maintenance.

---

## 3. La nuance clé à valoriser devant le jury

L'énoncé RNCP parle d'une *« organisation qui souhaite se préparer à la certification CSPN de l'ANSSI »*. Or :
- La **CSPN** certifie **un produit précis** (une application, un logiciel métier, un module), **pas une entreprise entière**.
- Si l'entreprise veut certifier son **organisation / son SMSI**, le référentiel adapté est **ISO/IEC 27001** (complété par ISO 27002).
- Les deux sont **complémentaires** : ISO 27001 prouve que l'entreprise maîtrise sa gouvernance sécurité, la CSPN prouve que son produit clé a été évalué par un CESTI agréé ANSSI.

Savoir poser cette distinction d'entrée montre immédiatement au jury un niveau **Expert (Niveau 7)**.

---

## 4. Feuille de route de préparation à la CSPN (étapes C5)

| Étape | Action | Livrable |
|---|---|---|
| **1. Cadrage TOE** | Figer le produit, sa version exacte et son environnement cible | Note de cadrage TOE |
| **2. Analyse de risque** | Conduire **EBIOS RM** pour qualifier biens sensibles, menaces et hypothèses | Dossier EBIOS RM |
| **3. Cible de sécurité** | Rédiger la cible de sécurité et la documentation d'installation/administration sécurisée | Cible de sécurité + guides utilisateur/admin |
| **4. Audit à blanc (pré-audit)** | Réaliser un audit technique interne ou PASSI (code, config, pentest) | Rapport d'audit & analyse d'écarts |
| **5. Remédiation** | Exécuter le plan d'action (C4) et vérifier chaque correctif | PV de contre-audit |
| **6. Dépôt & Évaluation CESTI** | Choisir un CESTI agréé, déposer le dossier à l'ANSSI, accompagner les échanges techniques | Certificat CSPN ANSSI |
| **7. Maintien** | Gérer les vulnérabilités post-certification et les montées de version | Processus de veille & maintien (lien BC02) |

---

## 5. Rappel express : ISO/IEC 27001 (`Stratégie-SI ch.2 § C`)

Si le jury interroge sur la certification **d'organisation** :
- Norme internationale pour un **SMSI** (Système de Management de la Sécurité de l'Information) ;
- Basée sur l'amélioration continue (**PDCA** : Plan–Do–Check–Act) ;
- Repose sur une analyse de risques (EBIOS RM ou ISO 27005), une **Déclaration d'Applicabilité (DdA / SoA)** et les **93 mesures** de l'Annexe A (alignées sur ISO/IEC 27002:2022) ;
- Certifiée par un organisme tiers accrédité COFRAC (cycle de 3 ans avec audits de surveillance annuels).
