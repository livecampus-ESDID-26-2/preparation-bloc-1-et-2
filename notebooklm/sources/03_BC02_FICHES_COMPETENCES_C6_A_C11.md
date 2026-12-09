# SOURCE 03 — Fiches de révision BC02 : Mettre en place une politique de sécurisation des applications (C6 à C11)

---

# Fiche C6 — Définir une politique de sécurité des applications

> **Compétence officielle (RNCP37173BC02) :** *« Définir une politique de sécurité des applications du système d'information adaptée à l'activité de l'entreprise, à l'aide des différents acteurs et procédures existantes, afin de répondre à ses enjeux. »*
>
> **Sources de cours :** `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 1) (gouvernance), `chapitre-2` (ISO 38500, RGPD, ISO 27001), `chapitre-6` (politique de sécurité SI, PCA/PRA), `chapitre-7` (gestion des non-conformités), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 3) (gouvernance cyber), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) (ANSSI).

---

## 1. De la PSSI à la Politique de Sécurité Applicative

- **PSSI (Politique de Sécurité des Systèmes d'Information)** : document stratégique validé par la direction qui fixe la vision, les **enjeux**, les **principes**, les **règles** et les **responsabilités** pour protéger les actifs informationnels (DICT : Disponibilité, Intégrité, Confidentialité, Traçabilité).
- **Politique de sécurité des applications** : déclinaison opérationnelle de la PSSI pour tout le parc applicatif (web, mobile, API, SaaS, logiciels internes) et tout son cycle de vie (conception → développement → tests → déploiement → maintenance → décommissionnement).

**Références reconnues :**
- **ANSSI** — *Guide d'élaboration d'une PSSI* et *Guide d'hygiène informatique* ;
- **ISO/IEC 27001** (clause 5.2 Politique) et **ISO/IEC 27002:2022** (notamment mesures 8.25 Cycle de vie de développement sécurisé, 8.26 Exigences de sécurité applicative, 8.27 Architecture sécurisée, 8.28 Codage sécurisé, 8.29 Tests de sécurité, 8.31 Séparation des environnements) ;
- **ISO 38500** (`Stratégie-SI ch.2 § A`) : gouvernance IT (Responsabilité, Stratégie, Acquisition, Performance, Conformité, Comportement humain) ;
- **OWASP SAMM** (*Software Assurance Maturity Model*) et **NIST SSDF** (SP 800-218) pour piloter la maturité logicielle.

---

## 2. Les acteurs à associer (`Stratégie-SI ch.1 & ch.6`)

Une politique rédigée seul dans un coin n'est jamais appliquée. Elle se co-construit avec :

| Acteur | Rôle dans la politique applicative |
|---|---|
| **Direction générale** | Sponsorise, valide, signe et alloue le budget (légitimité) |
| **RSSI / Expert sécurité** | Pilote la rédaction, aligne sur les risques et les normes, contrôle l'application |
| **DSI / Direction technique** | Assure la faisabilité technique et l'intégration dans les projets |
| **Lead Devs / Architectes / Ops** | Valident le réalisme des règles au quotidien (CI/CD, frameworks, déploiement) |
| **DPO / Juridique** | Vérifie la conformité **RGPD** (*Privacy by Design*), contrats sous-traitants, NIS2 |
| **Métiers / Product Owners** | Expriment la criticité des applications et les contraintes de disponibilité |
| **RH / Formation** | Coordonne le plan de formation et la sensibilisation *(lien C9–C11)* |

---

## 3. Structure type d'une Politique de Sécurité Applicative

1. **Objet, contexte et enjeux métier** : pourquoi cette politique existe (résultats d'audits passés, obligations RGPD/NIS2/clients, protection des données et de l'activité).
2. **Périmètre et classification des applications** : toutes les applis internes, externes et développées par des tiers, classées par criticité (ex. Niveau 1 Critique / Niveau 2 Sensible / Niveau 3 Standard selon la cartographie applicative et DICT).
3. **Principes directeurs** (alignés ANSSI `Méthodologie-Audit ch.4 § B`) :
   - *Security by Design* & *Privacy by Design* ;
   - Moindre privilège ;
   - Défense en profondeur ;
   - Séparation des responsabilités et des environnements (Dev / Recette / Prod) ;
   - Traçabilité des actions.
4. **Exigences obligatoires par domaine** :
   - **Développement** : respect du référentiel « Développeur Sécurité » *(C7)*, revue de code obligatoire, gestion des secrets hors code ;
   - **Tests et mise en production** : SAST/SCA/DAST obligatoires, **Go/No-Go sécurité** avant MEP, pentest annuel sur les applis critiques ;
   - **Gestion des vulnérabilités (SLA)** : ex. Critique < 48 h, Élevée < 7 j, Moyenne < 30 j, Faible < 90 j ;
   - **Accès & identités** : authentification forte (MFA), pas de compte partagé, revue périodique des droits ;
   - **Continuité & résilience** : intégration dans le **PCA / PRA** (`Stratégie-SI ch.6`), sauvegardes testées ;
   - **Sous-traitance & tiers** : clauses sécurité dans les contrats, exigences sur les API et prestataires (`Stratégie-SI ch.5`).
5. **Gouvernance, exceptions et cycle de vie** :
   - Processus de **dérogation** (temporaire, justifiée, validée par le RSSI + direction avec mesure compensatoire) ;
   - Contrôles et audits réguliers (`Stratégie-SI ch.7`) ;
   - Indicateurs (KPI) et **revue annuelle** (roue de Deming **PDCA**).

---

## 4. Comment l'adapter à l'entreprise dans une étude de cas

Ne jamais réciter une PSSI générique. Toujours la **relier aux 3 données d'entrée du sujet BC02** :
- **Résultats d'audits** → les règles les plus strictes visent les failles réellement trouvées ;
- **Cartographie applicative** → exigences proportionnées à la criticité des applis exposées Internet vs internes ;
- **Procédures et maturité existantes** → déploiement progressif (on ne bloque pas toute la prod du jour au lendemain : phase pilote puis généralisation).

---

# Fiche C7 — Mettre en place un référentiel « Développeur Sécurité »

> **Compétence officielle (RNCP37173BC02) :** *« Mettre en place un référentiel "développeur sécurité" à destination des développeurs, en définissant des protocoles de développement et de tests issus du Security by Design, afin d'élaborer des bonnes pratiques par l'utilisation des outils (framework, composants…) les plus pertinents. »*
>
> **Sources de cours & projets :** `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (MVC, PDO, entités immutables, sessions, auth), pratiques Symfony (framework sécurisé, Twig/CSRF/Doctrine), `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Bandit, Trivy, CI GitHub Actions), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ B Revue de code, § C Tests de sécurité), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) & `5`, `09-banque-references.md` (OWASP Top 10).

---

## 1. Les principes du *Security by Design*

Intégrer la sécurité **dès la conception** (*Shift Left*) plutôt qu'en fin de projet : corriger une faille en conception coûte 10 à 100 fois moins cher qu'en production.

- **Sécurité par défaut** : tout est fermé par défaut (liste blanche plutôt que liste noire).
- **Moindre privilège** : chaque utilisateur, service ou compte BDD n'a que les droits strictement nécessaires.
- **Défense en profondeur** : plusieurs barrières indépendantes (ex. validation front + validation back + requêtes préparées + compte BDD restreint).
- **Ne jamais faire confiance aux entrées** (*Zero Trust* sur les entrées) : valider, typer, échapper toute donnée entrante (formulaire, URL, header, cookie, API tierce).
- **Échec sécurisé (*Fail Secure*)** : en cas d'erreur, refuser l'accès et ne pas afficher de stack trace à l'utilisateur.
- **Réduction de la surface d'attaque** : désactiver les fonctions, endpoints et dépendances inutiles.
- **Privacy by Design** (RGPD, art. 25) : minimisation des données collectées, pseudonymisation/chiffrement, durée de conservation.

---

## 2. Le cycle de développement sécurisé (S-SDLC)

| Phase | Pratiques du référentiel | Outils / Standards |
|---|---|---|
| **1. Exigences** | User stories de sécurité, *abuse cases*, niveau d'exigence selon criticité | **OWASP ASVS** (L1/L2/L3) |
| **2. Conception** | **Threat modeling** (**STRIDE** : Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege), revue d'architecture | OWASP Threat Dragon |
| **3. Codage** | Règles de codage par techno, frameworks sûrs, zéro secret en dur, linters et hooks *pre-commit* | **OWASP Cheat Sheets**, Gitleaks / TruffleHog, ESLint / PHPStan |
| **4. Vérification** | **Revue de code obligatoire** (Peer Review + check-list sécu), tests unitaires sécurité, **SAST + SCA + DAST** | **Bandit**, **SonarQube**, **Semgrep** (SAST) · **Trivy**, Dependabot (SCA) · **OWASP ZAP**, **Burp Suite** (DAST) |
| **5. Déploiement** | Pipeline **CI/CD avec *security gates*** bloquantes, images Docker durcies/minimales, IaC vérifiée | GitHub Actions / GitLab CI, Trivy |
| **6. Maintenance** | **SBOM**, gestion des vulnérabilités, montées de version automatisées, veille CVE | Dependabot / Renovate, CERT-FR |

---

## 3. Choix des frameworks et composants sécurisés (exemples concrets de mes projets)

Un bon référentiel guide les développeurs vers des **frameworks qui sécurisent par défaut** :
- **PHP / Symfony** (pratiques Symfony, `12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) :
  - **SQLi** : ORM Doctrine ou **PDO avec requêtes préparées** obligatoires ;
  - **XSS** : échappement automatique par le moteur de templates (**Twig**) + en-tête `Content-Security-Policy` ;
  - **CSRF** : jetons anti-CSRF natifs sur tous les formulaires modifiant l'état ;
  - **Authentification & sessions** : hachage moderne (**Argon2id / bcrypt**), cookies `HttpOnly`, `Secure`, `SameSite`, régénération d'ID de session ;
  - **Contrôle d'accès** : RBAC / Voters côté serveur sur chaque route (jamais uniquement côté front) ;
  - **Architecture propre** : MVC + objets métier immutables (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`).
- **Critères de sélection d'une librairie tierce** : activement maintenue, absence de CVE critique ouverte, licence compatible, provenance vérifiée, inventoriée dans un **SBOM**.

---

## 4. Protocoles de développement et de tests (concret)

### Protocole de Pull Request / Revue de code (`Stratégie-SI ch.7 § B`)
1. Aucun `push` direct sur `main` ; branche dédiée + Pull Request obligatoire.
2. **Check-list sécurité PR** vérifiée par l'auteur et le relecteur (au moins 1 pair, ou un *Security Champion* pour les modules sensibles) :
   - [ ] Entrées validées côté serveur ?
   - [ ] Requêtes paramétrées (pas de concaténation SQL/OS) ?
   - [ ] Contrôle d'accès vérifié sur l'objet (anti-IDOR) ?
   - [ ] Aucun secret / clé API / mot de passe dans le diff ?
   - [ ] Erreurs gérées proprement sans fuite technique ?
   - [ ] Nouvelles dépendances vérifiées ?

### Protocole de tests automatisés en CI/CD (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`)

| Moment | Contrôle | Règle de blocage (*Security Gate*) |
|---|---|---|
| **Pre-commit (local)** | Scan de secrets (Gitleaks) + linter | Bloquant si secret détecté |
| **À chaque Pull Request** | **SAST** (Semgrep / Bandit / SonarQube) + **SCA** (Trivy / `npm audit` / `composer audit`) | **Bloquant** sur toute faille Critique ou Haute (sauf faux positif documenté et validé) |
| **Sur préproduction (nightly / release)** | **DAST** (OWASP ZAP) + scan image Docker (Trivy) | Bloquant avant mise en production si Critique/Haute |
| **Annuel / release majeure** | Test d'intrusion manuel (Burp Suite / PASSI) | Plan de remédiation validé avant/après MEP |

---

## 5. Format et adoption du référentiel

Pour qu'il soit réellement lu par les développeurs (et pas oublié dans un PDF de 200 pages) :
- Format **vivant** (wiki interne / dépôt Git versionné) ;
- Organisé **par stack de la cartographie applicative** (PHP/Symfony, JS/Node, Python, Docker…) ;
- Construit avec des exemples courts **« Mauvais code ❌ / Bon code ✅ »** issus des vrais audits de l'entreprise ;
- Relié directement au **modèle de Pull Request** et mis à jour par la **veille (C8)**.

---

# Fiche C8 — Organiser une veille technique, juridique et réglementaire

> **Compétence officielle (RNCP37173BC02) :** *« Évaluer les dernières vulnérabilités connues et les opportunités technologiques, en organisant une veille axée juridique, réglementaire et technique, afin de répondre aux enjeux de sécurité de l'entreprise. »*
>
> **Sources de cours :** `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 1) (cadre législatif France, acteurs), `chapitre-2` (menace cyber), `chapitre-3` (partage d'information), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 2) (RGPD, ISO 27001, CCPA), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ C, D), `09-banque-references.md`.

---

## 1. Les 3 axes obligatoires de la veille

### A. Veille technique (vulnérabilités & menaces)
- **CERT-FR** (`cert.ssi.gouv.fr`) : avis, alertes et bulletins d'actualité de l'ANSSI (référence n° 1 en France).
- **CVE / NVD** (National Vulnerability Database) : base officielle des vulnérabilités avec score **CVSS**.
- **CISA KEV** (*Known Exploited Vulnerabilities*) & **EPSS** : savoir quelles CVE sont **activement exploitées** sur le terrain (priorisation).
- **Avis éditeurs & écosystèmes** : GitHub Security Advisories, Symfony/PHP, Node/npm, Python, Docker, éditeurs cloud.
- **Communautés & référentiels** : OWASP, MITRE ATT&CK.

### B. Veille juridique et réglementaire (`Remédiation ch.1`, `Stratégie-SI ch.2`)
- **RGPD** & **CNIL** : protection des données personnelles, *Privacy by Design* (art. 25), sécurité des traitements (art. 32), **notification de violation sous 72 h** (art. 33), amendes jusqu'à 20 M€ ou 4 % du CA mondial.
- **Directive NIS2** : renforce les obligations de gestion des risques, sécurité de la chaîne d'approvisionnement et **notification d'incident (alerte précoce 24 h, notification 72 h)** pour les entités essentielles (EE) et importantes (EI).
- **Cyber Resilience Act (CRA)** *(règlement européen — clé pour les éditeurs de logiciels)* : impose la sécurité par conception, un **SBOM**, la gestion des vulnérabilités sur tout le cycle de vie et la notification des vulnérabilités activement exploitées (obligations de signalement dès septembre 2026, application complète fin 2027).
- **LPM (Loi de Programmation Militaire)** : obligations strictes pour les **OIV** (Opérateurs d'Importance Vitale).
- **DORA** : résilience opérationnelle numérique pour le secteur financier.
- **Code pénal (art. 323-1 à 323-8)** : atteintes aux STAD (encadre aussi légalement les audits et pentests).

### C. Veille sur les opportunités technologiques
L'énoncé cite explicitement *« les opportunités technologiques »* :
- Évaluer les nouveaux outils et standards qui renforcent la sécurité tout en réduisant la friction développeur : **Passkeys / WebAuthn**, gestionnaires de secrets modernes (Vault), outils **SAST/SCA nouvelle génération**, génération automatique de **SBOM**, **WAF / RASP**, analyse assistée par IA (en évaluant aussi ses risques : fuite de code source, hallucinations).

---

## 2. Comment organiser concrètement un dispositif de veille

Une veille sans processus finit en boîte mail pleine non lue. Il faut un **circuit en 5 étapes**, toujours **ciblé sur la cartographie applicative** de l'entreprise :

**Flux logique :**
- 2. Filtrage — (Croisement avec la cartographie / SBOM) -> 3. Qualification — (CVSS + EPSS + Exposition)
- 3. Qualification — (CVSS + EPSS + Exposition) -> 4. Action — (Ticket Jira / Patch / Mise à jour PSSI ou C7)
- 4. Action — (Ticket Jira / Patch / Mise à jour PSSI ou C7) -> 5. Diffusion — (Alerte urgente ou bulletin mensuel)

### Tableau d'organisation type (prêt pour l'étude de cas)

| Axe | Sources | Outils de collecte | Fréquence | Responsable | Sortie / Action |
|---|---|---|---|---|---|
| **Vulnérabilités critiques** | CERT-FR, CISA KEV, GitHub Advisories | Flux RSS (Feedly/Inoreader), bot Slack/Teams, **Dependabot / Trivy** | **Quotidienne / temps réel** | RSSI + DevSecOps | Ticket P1 si stack concernée (patch < 48 h) |
| **Technologique & OWASP** | OWASP, blogs sécu, éditeurs frameworks | Agrégateur RSS, newsletters sécu | **Mensuelle** | Security Champions + Architecte | Mise à jour du **référentiel C7**, POC d'outils |
| **Juridique & Réglementaire** | ANSSI, CNIL, Légifrance, EUR-Lex | Alertes CNIL/ANSSI, newsletter juridique | **Trimestrielle** | DPO + Juridique + RSSI | Mise à jour **PSSI (C6)**, plan de mise en conformité |

---

## 3. Règle d'or pour l'oral

- **Une veille utile est filtrée par le SBOM / la cartographie** : inutile d'alerter une équipe PHP/Symfony sur une faille Java Spring, sauf si un outil tiers l'utilise.
- **Une veille doit produire une action traçable** : soit un ticket de correction, soit une mise à jour du référentiel C7 / de la PSSI C6, soit un thème d'atelier de formation C10.

---

# Fiche C9 — Analyser les compétences des équipes en sécurité

> **Compétence officielle (RNCP37173BC02) :** *« Analyser les compétences des équipes en matière de sécurité des applications, au moyen de questionnaires et d'entretiens, afin de concevoir et mettre en place un plan de formation. »*
>
> **Épreuve BC02 :** *« Le candidat dispose des **résultats d'une enquête** pour connaître le niveau de chacun des collaborateurs, la cartographie des applications du SI et les résultats des audits de sécurité… »*
>
> **Note :** Compétence absente des modules techniques ; cette fiche fournit la méthodologie complète prête à appliquer sur les données d'entrée du jour J.

---

## 1. Objectif de C9

Éviter la formation « taille unique » (trop basique pour les seniors, trop complexe pour les juniors, déconnectée des vraies failles de l'entreprise). L'analyse des compétences sert à **diagnostiquer précisément les écarts entre le niveau actuel et le niveau requis** par chaque poste.

---

## 2. Les 3 sources à croiser impérativement

1. **Le questionnaire / l'enquête de niveau** *(donné dans le sujet)* :
   - Donne le niveau **déclaré** ou **testé** de chaque collaborateur par thématique (OWASP Top 10, authentification, gestion des secrets, cryptographie, revue de code, CI/CD, RGPD…).
   - *Attention au biais d'auto-évaluation* : certains surestiment ou sous-estiment leur niveau.
2. **Les résultats d'audits de sécurité** *(donnés dans le sujet)* :
   - Révèlent les **lacunes réelles** sur le terrain ! Si 80 % des devs déclarent « maîtriser les injections SQL » mais que l'audit en trouve 4 en production, il y a un **écart critique à traiter en priorité**.
3. **Les entretiens ciblés** *(à proposer en complément)* :
   - Entretiens individuels ou avec les Tech Leads / managers (15–30 min) pour comprendre : les freins quotidiens (manque de temps, outils mal intégrés), les préférences pédagogiques (ateliers pratiques vs vidéos), les **candidats volontaires pour devenir Security Champions**, et les éventuels **besoins d'aménagements (handicap / RGAA — lien C11)**.

---

## 3. Construire la matrice de compétences

Définir une **échelle claire à 4 niveaux** :

| Niveau | Libellé | Capacité attendue |
|---|---|---|
| **0** | **Non initié** | Ne connaît pas la notion ou ne l'applique pas |
| **1** | **Sensibilisé / Débutant** | Comprend le risque, a besoin d'accompagnement pour appliquer les bonnes pratiques |
| **2** | **Opérationnel / Autonome** | Applique les règles du référentiel au quotidien et corrige les failles courantes |
| **3** | **Avancé / Référent** | Sait faire du threat modeling, de la revue de code sécurité, peut accompagner ses pairs (*Security Champion*) |

### Exemple de matrice exploitable

| Collaborateur / Profil | Stack (carto) | OWASP / Code sûr | Auth & Accès | Secrets & CI/CD | Security by Design | Niveau global | Groupe cible |
|---|---|---|---|---|---|---|---|
| Dev Junior A | PHP / Symfony | 0 | 1 | 0 | 0 | **Débutant** | Parcours Socle (G1) |
| Dev Confirmé B | JS / Node | 2 | 1 | 1 | 1 | **Intermédiaire** | Parcours Pratique (G2) |
| Lead Dev C | PHP / Docker | 2 | 2 | 2 | 1 | **Avancé** | Parcours Architecte / **Security Champion** (G3) |
| DevOps D | Docker / CI | 1 | 2 | 3 | 1 | **Ops** | Parcours DevSecOps (G4) |
| Product Owner E | Métier | 0 | 0 | 0 | 1 | **Non-tech** | Sensibilisation Risques & Conformité (G5) |

---

## 4. Comment exploiter cette analyse pour concevoir le plan (lien C10)

De la matrice, on déduit **4 sorties concrètes** :
1. **La cartographie des lacunes prioritaires** : thèmes où le niveau moyen est le plus bas **et** qui correspondent aux failles d'audit + aux applis les plus critiques de la cartographie.
2. **La segmentation en groupes de niveau / métiers** : éviter de mélanger juniors, leads et managers dans le même atelier.
3. **Le niveau cible par profil** : ex. tout développeur doit atteindre au moins le **niveau 2** sur l'OWASP Top 10 et le référentiel C7 ; les Tech Leads le **niveau 3** sur le *Security by Design*.
4. **L'identification des relais internes** : repérer les profils de niveau 2–3 motivés pour former le réseau de **Security Champions**.

---

# Fiche C10 — Sensibiliser et former les équipes (Plan de formation & Security by Design)

> **Compétence officielle (RNCP37173BC02) :** *« Sensibiliser et former les équipes, à un niveau approprié, aux meilleures pratiques de sécurité, risque et conformité à travers un plan de formation, afin d'améliorer leur niveau de compréhension des problématiques de sécurité informatique. »*
>
> **Épreuve BC02 :** *« Étude de cas portant sur une entreprise qui souhaite **former ses développeurs** à travers des **ateliers de développements sécurisés** et notamment sur le **Security by Design**… »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) (§ D Sensibilisation à la cybersécurité selon l'ANSSI), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 6) (formation PCA/PRA), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 1) (§ C).  
> **Compléments :** modèle d'évaluation **Kirkpatrick**, programme **Security Champions**, pédagogie par ateliers pratiques.

---

## 1. Principes de sensibilisation selon l'ANSSI (`Méthodologie-Audit ch.4 § D`)

La sensibilisation vise à :
- Développer une **culture de sécurité** (évangéliser, donner envie, ne pas culpabiliser) ;
- **Réduire les erreurs humaines** ;
- Améliorer la **détection et la réaction** face aux incidents ;
- Favoriser l'**adhésion** aux règles et procédures (PSSI C6 et référentiel C7).

**Différenciation par public recommandée par l'ANSSI :**
1. **Sensibilisation générale** pour tous les collaborateurs (hygiène, phishing, mots de passe, RGPD) ;
2. **Formation technique ciblée** pour les développeurs, administrateurs et Ops ;
3. **Actions spécifiques** pour les décideurs, managers et Product Owners (risques, conformité, arbitrage coût/risque).

---

## 2. Architecture d'un plan de formation complet

Un plan de formation crédible devant le jury contient toujours **7 éléments** :
1. **Objectifs pédagogiques** mesurables (liés aux lacunes de C9 et aux failles d'audit) ;
2. **Publics cibles et parcours différenciés** (groupes issus de la matrice C9) ;
3. **Programme détaillé des modules et ateliers** (contenus, formats, durées) ;
4. **Modalités pédagogiques** (privilégier la **pratique** pour les développeurs !) ;
5. **Planning de déploiement** (compatible avec les sprints / la production) ;
6. **Ressources et budget** (formateur interne/externe, plateformes de labs, temps dégagé) ;
7. **Évaluation de l'efficacité et suivi** (indicateurs + maintien dans le temps).

---

## 3. Formats pédagogiques qui marchent avec des développeurs

Les slides théoriques de 3 heures ne changent pas les habitudes de code. Privilégier :
- **Ateliers pratiques *Attack & Fix*** (demi-journée) : les devs exploitent une faille réelle (ex. SQLi, XSS, IDOR) sur un environnement de bac à sable (**OWASP Juice Shop**, **WebGoat**, **DVWA**, **Root-Me**), puis la corrigent dans le code ;
- **Atelier *Security by Design* & Threat Modeling** : à partir d'une vraie fonctionnalité de l'entreprise, dessiner l'architecture et lister les menaces (**STRIDE**) + contre-mesures ;
- **Revues de code collectives (*Secure Code Review*)** : analyser ensemble des extraits anonymisés issus des audits internes ;
- **CTF interne (Capture The Flag)** : ludique, fédérateur, idéal en clôture de trimestre ;
- **Micro-learning / *Lunch & Learn*** (30–45 min mensuels) : un sujet ciblé (ex. gestion des secrets, nouvelle CVE de la veille C8) ;
- **Onboarding sécurité** : parcours obligatoire pour tout nouvel arrivant.

---

## 4. Pérenniser : le réseau de *Security Champions*

Un RSSI ou expert sécurité seul ne peut pas être derrière chaque développeur.
- **Principe** : désigner **1 développeur volontaire par équipe/squad** comme relais sécurité.
- **Rôle** : participe aux revues de code sensibles, aide au threat modeling, remonte les difficultés terrain, relaie la veille C8.
- **Condition de succès** : du **temps officiellement dédié** (ex. 10 % / 0,5 jour par semaine), une formation avancée et une reconnaissance managériale.

---

## 5. Mesurer l'efficacité : modèle de Kirkpatrick & KPI

Pour prouver à la direction que le budget formation sert à quelque chose, évaluer à **4 niveaux (Kirkpatrick)** :

| Niveau | Ce qu'on mesure | Outil / KPI concret |
|---|---|---|
| **1. Réaction** | Satisfaction et pertinence perçue | Questionnaire à chaud (objectif : > 4/5) + taux de participation (> 90 %) |
| **2. Apprentissage** | Acquisition des connaissances | Quiz avant / après formation + réussite aux challenges labs |
| **3. Comportement** | Application réelle au quotidien | Taux d'utilisation de la check-list PR, adoption du référentiel C7, baisse des alertes SAST sur les nouvelles PR |
| **4. Résultats** | Impact sécurité pour l'entreprise | **Baisse du nombre de vulnérabilités critiques/hautes** à l'audit suivant, réduction du temps moyen de correction (MTTR) |

---

# Fiche C11 — Adapter la formation au handicap (RGAA)

> **Compétence officielle (RNCP37173BC02) :** *« Utiliser le référentiel général d'amélioration de l'accessibilité (RGAA), afin d'adapter la formation interne de la sécurité aux personnes handicapées. »*
>
> **Note :** Compétence **absente des modules de cours**, souvent oubliée par les candidats et **très rentable** à maîtriser pour le jury (elle est évaluée explicitement dans BC02).

---

## 1. Qu'est-ce que le RGAA ?

- **RGAA** : **Référentiel Général d'Amélioration de l'Accessibilité** (version en vigueur : **RGAA 4.1**, **106 critères** répartis en **13 thématiques** : images, cadres, couleurs, multimédia, tableaux, liens, scripts, éléments obligatoires, structuration de l'information, présentation, formulaires, navigation, consultation).
- Il traduit en France la norme internationale **WCAG 2.1** (niveau AA) du W3C.
- **Cadre légal** : loi du 11 février 2005 (art. 47) — obligatoire pour les services publics et les entreprises privées réalisant plus de 250 M€ de CA en France, et **bonne pratique d'inclusion** pour toute formation interne (obligation d'aménagement raisonnable pour les salariés en situation de handicap).

### Les 4 principes fondamentaux (POUR / WCAG)
1. **Perceptible** : l'information peut être perçue par tous les sens (alternatives textuelles, sous-titres, contrastes).
2. **Utilisable** : l'interface et les supports sont navigables (clavier, temps suffisant, pas de piège).
3. **Compréhensible** : contenu lisible, structure claire, comportement prévisible.
4. **Robuste** : compatible avec les technologies d'assistance (lecteurs d'écran comme NVDA, JAWS, VoiceOver).

---

## 2. Adaptations concrètes d'une formation cybersécurité selon le RGAA

Ne pas rester théorique : décliner **par type de support** utilisé dans les ateliers Security by Design (C10) :

| Support de formation | Critères RGAA appliqués | Actions concrètes |
|---|---|---|
| **Slides & PDF (supports de cours)** | Couleurs, images, structuration | • Contraste texte/fond suffisant (ratio ≥ 4,5:1 pour le texte normal, ≥ 3:1 pour le grand texte)<br>• **Ne jamais transmettre d'information uniquement par la couleur** (ex. dans une matrice de risques : ajouter le texte « Critique / Élevé » ou une icône en plus du rouge/orange)<br>• **Texte alternatif (`alt`)** sur tous les schémas d'architecture et captures d'écran<br>• Hiérarchie de titres réelle (`H1 → H2 → H3`), police sans-serif lisible, **PDF balisé** (accessible aux lecteurs d'écran) |
| **Vidéos / e-learning / replays** | Multimédia | • **Sous-titres synchronisés** (handicap auditif)<br>• **Transcription textuelle** complète téléchargeable<br>• **Audiodescription** ou description orale systématique de ce qui est montré à l'écran lors des démos |
| **Plateforme LMS & Quiz** | Navigation, formulaires, scripts | • **Navigation 100 % au clavier** (tabulation logique, focus visible)<br>• Étiquettes (`<label>`) liées aux champs de formulaire, messages d'erreur explicites<br>• **Pas de limite de temps stricte** (ou possibilité de temps majoré) |
| **Ateliers pratiques / Labs (Burp, Juice Shop, code)** | Utilisable, robuste | • Privilégier des outils en ligne de commande ou des interfaces compatibles lecteur d'écran ; proposer un **binômage (*pair programming*)** si un outil graphique est peu accessible<br>• Fournir les **énoncés et extraits de code en texte brut / Markdown** (jamais uniquement en capture d'écran !)<br>• En présentiel : salle accessible PMR, pauses régulières, option distanciel |

---

## 3. Démarche organisationnelle (avant, pendant, après)

1. **En amont (lien C9)** : inclure dans le questionnaire d'inscription une question simple et bienveillante sur les **besoins d'aménagements spécifiques**, en coordination avec le **référent handicap** de l'entreprise (ou les RH / médecine du travail).
2. **Conception** : vérifier les supports avec des outils gratuits avant diffusion (**Contrast Checker**, vérificateur d'accessibilité Word/PowerPoint/PDF, **WAVE / Axe DevTools** pour le portail de formation).
3. **Évaluation** : recueillir le retour des participants sur l'accessibilité dans le questionnaire de satisfaction (Kirkpatrick niveau 1) et corriger les supports.

---

## 4. Phrase clé à placer devant le jury

> *« L'accessibilité RGAA ne concerne pas uniquement le handicap visible : structurer les documents, éviter le code en capture d'écran, sous-titrer les vidéos et ne pas coder les criticités uniquement par la couleur rend la formation plus claire et exploitable pour **tous** les développeurs. »*
