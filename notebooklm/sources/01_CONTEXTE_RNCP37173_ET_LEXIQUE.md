# SOURCE 01 — Contexte officiel RNCP37173 (BC01 & BC02) et Lexique technique de référence

---

# Préparation BC01 & BC02 — Titre RNCP37173

> **Expert en sécurité des développements informatiques** (niveau 7, Bac+5)  
> Document de cadrage : *qu'est-ce qu'on attend de moi ?*

Ce document explique **le titre**, puis **ce que chacun des deux blocs exige**, compétence par compétence, avec les connaissances à maîtriser et la forme de l'épreuve.

- Les passages en *« citation »* reprennent **mot pour mot** la fiche officielle France Compétences.
- Les parties **« Ce qu'il faut savoir »** et **« Ce que le jury attend probablement »** sont **mon interprétation** : elles sont à confronter avec le sujet réel et avec les consignes de l'épreuve.

---

## 1. Le titre en bref

| Élément | Valeur |
|---|---|
| Intitulé | Expert en sécurité des développements informatiques |
| Code | **RNCP37173** |
| Niveau | **7** (équivalent Bac+5 / Master) |
| Certificateur | AIROBJECT |
| Enregistré le | 14/12/2022, pour 3 ans |
| État de la fiche | **Inactive** depuis le 14/12/2025 (fin d'enregistrement) |
| Dernière délivrance possible | **14/12/2029** : les promotions déjà engagées peuvent encore être certifiées |
| Codes ROME | M1802 (expertise et support SI), M1805 (études et développement informatique) |
| Références métier citées | **ANSSI**, **OWASP**, ISRG |

### Le métier visé (résumé de la fiche)

Un profil capable de **sécuriser toutes les plateformes applicatives** de l'entreprise (logiciel, web, mobile), de **définir la politique de sécurité** et de jouer un **rôle de prévention**, pour garantir la sécurité d'une application **de sa conception à son déploiement et à sa maintenance**.

Constat de départ de la fiche : la sécurité reste trop souvent *« un sujet de fin de projet »*, alors qu'il est beaucoup plus difficile et coûteux de sécuriser une application après coup. C'est le fil rouge **Security by Design**.

### Les 5 blocs

| Bloc | Intitulé | Compétences* | Épreuve (étude de cas) |
|---|---|---|---|
| **BC01** | **Auditer la sécurité des applications d'un SI** | C1 → C5 | Préparer une organisation à la **certification CSPN de l'ANSSI** à l'aide d'une **méthode d'analyse de risque** |
| **BC02** | **Mettre en place une politique de sécurisation des applications** | C6 → C11 | **Former les développeurs** par des ateliers de développement sécurisé / **Security by Design** |
| BC03 | Concevoir et développer une application sécurisée | C12 → C17 | Nouvelle fonctionnalité sécurisée (web + mobile) d'une application SaaS |
| BC04 | Piloter un projet d'application sécurisée | C18 → C24 | Tests de fin de projet d'évolution avant déploiement |
| BC05 | Déployer et maintenir la sécurisation des applications d'un SI | C25 → C32 | Analyse d'un incident sur une application cloud en production |

\* La numérotation C1–C32 est **déduite** de l'ordre de la fiche, par ordre d'apparition sur la fiche (C1–C5 pour BC01, C6–C11 pour BC02). Ces numéros n'apparaissent pas sur la fiche.

### Règles de certification

- **Modalité d'évaluation : études de cas**, une par bloc.
- Le titre complet n'est obtenu qu'en **validant les 5 blocs**.
- Pour se présenter aux épreuves, il faut avoir **participé aux évaluations en cours de formation** et **rendu les travaux demandés**.
- **Jury** : 1 responsable pédagogique et **2 professionnels externes** qui ne me connaissent pas et exercent le métier depuis au moins 3 ans. Le président du jury est l'un de ces professionnels extérieurs.
  → Il faut donc parler **comme un consultant face à un client**, et non comme un étudiant face à son professeur.

---

## 2. BC01 — Auditer la sécurité des applications d'un système d'information

### 2.1 Activité visée (texte officiel)

> *« L'expert en sécurité des développements informatiques doit garantir la conformité de l'application d'une entreprise avec un ensemble spécifique de critères de sécurité. Pour cela il procède à une analyse des risques reposant sur une méthodologie d'audit et d'analyse de risque reconnue. Il identifie les risques pour en dégager les causes potentielles et analyse ces résultats. Il en déduit un plan d'action permettant de renforcer la sécurité. Ces différentes actions doivent permettre à l'entreprise d'être en mesure de valider une accréditation d'une certification reconnue. »*

**En une phrase :** je dois savoir mener **un audit complet**, du plan d'audit jusqu'au plan d'action, dans le but de **préparer une certification**.

### 2.2 L'épreuve

> *« Étude de cas portant sur une organisation qui souhaite se préparer à la **certification CSPN de l'ANSSI** en s'appuyant sur une **méthodologie d'analyse de risque** afin de qualifier les enjeux, les menaces des applications du SI. »*

Trois mots-clés de l'énoncé à maîtriser absolument :

1. **CSPN** : savoir précisément ce que c'est (voir 2.4).
2. **Méthodologie d'analyse de risque** : en France, la référence est **EBIOS Risk Manager** (ANSSI).
3. **Qualifier les enjeux et les menaces** : valeurs métier, biens supports, sources de risque, scénarios, gravité et vraisemblance.

### 2.3 Les 5 compétences, une par une

#### C1 — Définir un plan d'audit

> *« Définir un plan d'audit adapté en termes de moyens, ressources, organisation et contraintes réglementaires, par l'application d'une méthodologie d'audit, afin de déterminer précisément les failles et non conformités des applications d'un système d'information. »*

**Ce qu'il faut savoir**
- Les étapes d'un audit : **cadrage → collecte → tests et analyse → analyse des résultats → rapport → restitution**.
- **Périmètre** : ce qui est audité et ce qui ne l'est pas, avec une **validation formelle** (convention d'audit, autorisation écrite). Tester sans autorisation est une infraction pénale (atteinte à un STAD, art. 323-1 du Code pénal).
- **Approches** : boîte noire, grise ou blanche, et ce que chacune permet ou ne permet pas.
- **Types d'audit** du référentiel **PASSI** (ANSSI) : architecture, configuration, **code source**, **tests d'intrusion**, organisationnel et physique.
- **Moyens et ressources** : jours-homme, profils (auditeur, pentesteur), outils (Burp Suite, OWASP ZAP, Nessus/OpenVAS, Nmap, SonarQube, Semgrep, Trivy…), environnement de test ou de production.
- **Organisation** : calendrier, jalons, plages horaires autorisées, interlocuteurs, réunion de lancement, procédure d'arrêt d'urgence.
- **Contraintes réglementaires** : RGPD (données manipulées pendant l'audit), confidentialité, NIS2 selon le secteur, exigences contractuelles.
- **Méthodologies et référentiels d'audit** : ISO 19011 (lignes directrices de l'audit), référentiel PASSI, **OWASP WSTG** (guide de test web), **OWASP ASVS** (niveaux d'exigence applicative), **OWASP MASVS** (mobile).

**Livrable type :** un **plan d'audit**, c'est-à-dire un tableau qui précise les objectifs, le périmètre, les méthodes, les ressources, le planning, les risques de l'audit lui-même et les contraintes.

#### C2 — Conduire une analyse de sécurité / analyse de risque

> *« Conduire une analyse de sécurité de l'information et des données des applications d'un système d'information, en s'appuyant sur un plan d'audit, afin d'identifier les risques et menaces et d'en dégager les causes. »*

**Ce qu'il faut savoir**
- **EBIOS Risk Manager** et ses **5 ateliers** :
  1. **Cadrage et socle de sécurité** : missions, **valeurs métier**, **biens supports**, événements redoutés et gravité, socle (référentiels applicables, écarts).
  2. **Sources de risque** : couples source de risque / objectif visé (SR/OV).
  3. **Scénarios stratégiques** : écosystème, parties prenantes, chemins d'attaque de haut niveau.
  4. **Scénarios opérationnels** : modes opératoires techniques, vraisemblance.
  5. **Traitement du risque** : mesures, risques résiduels, cadre de suivi.
- **Critères DICT/DICP** : Disponibilité, Intégrité, Confidentialité, Traçabilité/Preuve.
- Les autres méthodes, pour les **citer et comparer** : ISO/IEC 27005 (gestion du risque), MEHARI, et la modélisation de menaces applicatives **STRIDE**.
- **Vulnérabilités applicatives** : **OWASP Top 10** (injection, contrôle d'accès défaillant, défaillances cryptographiques, mauvaise configuration, composants vulnérables, authentification…), CWE, CVE.
- **Cotation** : **CVSS** (score de base, vecteur), et le croisement gravité × vraisemblance d'EBIOS.
- **Remonter aux causes** : distinguer le **symptôme** (« injection SQL sur /login ») de la **cause racine** (« pas de requêtes préparées, pas de revue de code, pas de SAST dans la CI, pas de formation »). Outils possibles : les 5 pourquoi, le diagramme d'Ishikawa.

👉 Le cours EBIOS RM sur le cas **MetalTech** est intégré dans [`12-cours-de-reference/02-ebios-rm-metaltech.md`](12-cours-de-reference/02-ebios-rm-metaltech.md).

#### C3 — Analyser les écarts et rédiger le rapport d'audit

> *« Analyser les écarts au regard des procédures définis au plan d'audit en rédigeant un rapport d'audit, afin de déterminer le plan d'action permettant de renforcer la sécurité des applications et du SI. »*

**Ce qu'il faut savoir**
- **Analyse d'écarts** (gap analysis) : comparer l'**existant** à un **référentiel** (exigences CSPN de la cible de sécurité, ASVS, ISO 27002, guides ANSSI) et classer chaque point en conforme, partiellement conforme ou non conforme.
- **Structure d'un rapport d'audit** :
  1. Synthèse managériale (1 à 2 pages, niveau de risque global, top 5 des actions) ;
  2. Contexte, périmètre, méthodologie et limites ;
  3. Constats détaillés : pour chaque vulnérabilité, sa description, sa **preuve**, son impact, sa criticité (CVSS) et la recommandation associée ;
  4. Tableau des écarts par rapport au référentiel ;
  5. Recommandations priorisées et **plan d'action** ;
  6. Annexes (outils, journaux, captures d'écran).
- Écrire pour **deux publics** : la direction (risques, coûts, priorités) et les techniciens (comment reproduire, comment corriger).

#### C4 — Établir un plan d'action

> *« Établir un plan d'action comportant les mesures de sécurité techniques et organisationnelles correctives et préventives, afin de corriger les non conformités et remédier aux failles de sécurité des applications et de leurs interactions avec le système d'information. »*

**Ce qu'il faut savoir** : croiser **deux axes**.

| | **Correctif** (on répare) | **Préventif** (on empêche que ça revienne) |
|---|---|---|
| **Technique** | Patch, requêtes préparées, correction du contrôle d'accès, rotation des secrets, configuration du WAF | SAST/DAST/SCA dans la CI, durcissement, en-têtes de sécurité, MFA, gestion des secrets |
| **Organisationnel** | Revue des droits, procédure d'incident, communication | PSSI, référentiel de développement sécurisé, formation, revue de code obligatoire, veille |

- Chaque action doit avoir un **responsable**, une **échéance**, une **priorité** (quick wins, court, moyen ou long terme), un **coût ou une charge**, et un **indicateur** de suivi.
- **Prioriser selon le risque** (gravité × vraisemblance, CVSS), et non selon la facilité.
- Garder en tête les **interactions avec le SI** : API, annuaire LDAP/AD, bases de données, services tiers, cloud.
- Le plan correspond à l'**atelier 5 d'EBIOS RM** (traitement du risque, risque résiduel accepté).

#### C5 — Préparer l'entreprise à la certification

> *« Préparer l'entreprise à la certification en sécurité de l'information, par une démarche d'accréditation à partir d'une norme de certification, afin de rassurer les clients et les partenaires. »*

**Ce qu'il faut savoir**
- Ne pas confondre les termes (le jury peut tester ce point) :
  - **Certification** : un organisme tiers atteste qu'un **produit** (CSPN, Critères Communs) ou un **système de management** (ISO 27001) respecte un référentiel.
  - **Qualification** : recommandation de l'**ANSSI** pour un produit ou un prestataire (PASSI, PRIS, PDIS, SecNumCloud).
  - **Accréditation** : reconnaissance de la compétence de l'**organisme évaluateur lui-même** (par le COFRAC, par exemple).
- La démarche de préparation : choisir le référentiel, **analyse d'écarts initiale**, plan de mise en conformité, documentation, **audit à blanc**, choix de l'évaluateur, évaluation, suivi et maintien.
- **ISO/IEC 27001** (SMSI, roue de Deming PDCA, déclaration d'applicabilité, 93 mesures de l'annexe A alignées sur l'ISO 27002:2022) : à citer comme alternative ou complément si le jury demande « et pour l'organisation ? ».

### 2.4 Zoom indispensable : la CSPN

| Point | À retenir |
|---|---|
| Nom | **Certification de Sécurité de Premier Niveau** |
| Délivrée par | **ANSSI** |
| Objet | **Un produit** (logiciel ou matériel), et non une organisation |
| Évaluateur | Un **CESTI** (Centre d'Évaluation de la Sécurité des Technologies de l'Information) agréé par l'ANSSI |
| Principe | Évaluation **en temps et coût contraints** (de l'ordre de 25 jours-homme, plus s'il y a de la cryptographie), en **boîte noire / conformité + tests de vulnérabilité** |
| Document clé | La **cible de sécurité** : description du produit, de son environnement, des **biens sensibles**, des **menaces**, des **hypothèses** et des **fonctions de sécurité** |
| Résultat | Certificat publié par l'ANSSI (ou rapport d'échec), avec une durée de validité |
| Alternative plus lourde | **Critères Communs** (ISO/IEC 15408, niveaux EAL) : reconnaissance internationale, mais beaucoup plus long et coûteux |

**Le point à faire valoir devant le jury** : l'énoncé parle d'une *« organisation qui veut se préparer à la CSPN »*. Or la CSPN certifie **un produit**. Il faut donc :
1. **Identifier le produit ou l'application** à certifier et son périmètre (la *TOE*, Target of Evaluation) ;
2. Utiliser **EBIOS RM** pour en tirer les **biens sensibles, les menaces et les hypothèses**, c'est-à-dire la matière de la **cible de sécurité** ;
3. **Auditer** l'application par rapport à cette cible (code, configuration, tests d'intrusion) ;
4. Corriger avec le **plan d'action** **avant** de passer devant le CESTI.

C'est exactement l'enchaînement C1 → C5.

### 2.5 Ce que le jury attend probablement (BC01)

- [ ] Un **plan d'audit** clair et réaliste (C1)
- [ ] Une **analyse de risque EBIOS RM** au moins simplifiée : valeurs métier, biens supports, événements redoutés, SR/OV, scénarios, cotation (C2)
- [ ] Des **constats** reliés à des **causes racines** (C2)
- [ ] Un **tableau d'écarts** et un **rapport d'audit** structuré (C3)
- [ ] Un **plan d'action** technique et organisationnel, correctif et préventif, priorisé (C4)
- [ ] Une **feuille de route vers la CSPN**, avec une ébauche de **cible de sécurité** (C5)
- [ ] Un **vocabulaire précis** : CSPN, CESTI, PASSI, EBIOS RM, CVSS, OWASP, certification / qualification / accréditation

---

## 3. BC02 — Mettre en place une politique de sécurisation des applications

### 3.1 Activité visée (texte officiel)

> *« Sur l'appui de son expérience, des procédures internes et des résultats d'audit potentiels, l'expert en sécurité des développements informatiques définit la politique de sécurité des développements informatiques de l'entreprise. Il effectue une veille permanente technique et règlementaire pour se tenir informé des failles pouvant être exploitées par des cybercriminels, au regard des technologies et composants utilisés par l'entreprise. Il coordonne le plan de formation des équipes. Il évangélise et anime des ateliers de formations pour sensibiliser notamment les équipes de développements aux meilleures pratiques. »*

**En une phrase :** à partir des résultats d'audit (ce qui fait le lien avec le BC01), je dois **définir la politique**, **outiller les développeurs**, **faire de la veille** et **former les équipes**.

### 3.2 L'épreuve

> *« Étude de cas portant sur une entreprise qui souhaite **former ses développeurs** à travers des **ateliers de développements sécurisés** et notamment sur le **Security by Design**. Le candidat dispose des **résultats d'une enquête** pour connaître le niveau de chacun des collaborateurs, la **cartographie des applications** du SI et les **résultats des audits de sécurité** et des actions mises en place par l'entreprise. »*

**Les données d'entrée (enquête, cartographie, audits) indiquent la démarche attendue :**
- **Enquête de niveau** → analyse des compétences → **plan de formation** différencié (C9, C10)
- **Cartographie applicative** → technologies et composants utilisés → cible de la **veille** et du **référentiel** (C7, C8)
- **Résultats d'audit** → failles récurrentes → **priorités** de la politique et contenu des ateliers (C6, C7)

### 3.3 Les 6 compétences, une par une

#### C6 — Définir une politique de sécurité des applications

> *« Définir une politique de sécurité des applications du système d'information adaptée à l'activité de l'entreprise, à l'aide des différents acteurs et procédures existantes, afin de répondre à ses enjeux. »*

**Ce qu'il faut savoir**
- **La PSSI** : document qui exprime les **enjeux**, les **principes**, les **règles** et les **responsabilités**. Références : le guide d'élaboration de PSSI de l'ANSSI, ISO/IEC 27001 (clause 5.2, politique) et ISO/IEC 27002 (mesures, notamment 8.25 à 8.31 sur le développement sécurisé).
- La **politique de sécurité applicative** en est une déclinaison : exigences selon la criticité de l'application, cycle de développement sécurisé, gestion des dépendances, des secrets et des environnements, tests obligatoires avant mise en production, gestion des vulnérabilités (délais de correction selon la criticité), journalisation, sous-traitance.
- **Les acteurs** à mobiliser : direction (validation, budget), **RSSI**, **DSI**, **DPO** (RGPD), chefs de projet, développeurs et Ops, métiers, achats et juridique (contrats avec les prestataires).
- **Adaptée à l'activité** : partir des enjeux métier et des risques (EBIOS, résultats du BC01), et non d'une liste générique.
- Les **cadres de maturité** : **OWASP SAMM** (pour évaluer puis faire progresser la sécurité logicielle), NIST SSDF (SP 800-218).
- **Cycle de vie** : rédaction, validation par la direction, communication, application, contrôle, revue annuelle (PDCA).

#### C7 — Mettre en place un référentiel « développeur sécurité »

> *« Mettre en place un référentiel "développeur sécurité" à destination des développeurs, en définissant des protocoles de développement et de tests issus du Security by Design, afin d'élaborer des bonnes pratiques par l'utilisation des outils (framework, composants…) les plus pertinents. »*

**Ce qu'il faut savoir**
- **Security by Design** : intégrer la sécurité **dès la conception** (shift left). Principes associés : moindre privilège, défense en profondeur, sécurité par défaut, réduction de la surface d'attaque, échec sécurisé (fail secure), ne jamais faire confiance aux entrées, séparation des responsabilités. Le **Privacy by Design** (RGPD, art. 25) en est le pendant pour les données personnelles.
- **S-SDLC**, le cycle de développement sécurisé, phase par phase :

| Phase | Pratique / outil |
|---|---|
| Exigences | Exigences de sécurité issues d'**OWASP ASVS**, user stories de sécurité, abuse cases |
| Conception | **Threat modeling** (STRIDE, OWASP Threat Dragon), revue d'architecture |
| Codage | Règles de codage (OWASP Cheat Sheets, guides ANSSI), **frameworks sûrs** (ORM, protection CSRF et échappement natifs : Symfony, Laravel, Django…), gestion des secrets, linters, hooks de pre-commit |
| Vérification | **SAST** (SonarQube, Semgrep), **SCA** et dépendances (Dependabot, OWASP Dependency-Check, Trivy), **DAST** (OWASP ZAP), revue de code par les pairs, tests unitaires de sécurité |
| Déploiement | CI/CD avec des **seuils bloquants** (security gates), scan des images, IaC sécurisée |
| Maintenance | Gestion des vulnérabilités, SBOM, mises à jour, bug bounty |

- **Protocoles de tests** : ce qui est obligatoire, à quel moment, par qui, avec quel seuil de blocage, et ce qu'on fait des faux positifs.
- **Choix des composants** : composants maintenus, licence, historique de CVE, popularité, **SBOM**.
- **Format du référentiel** : wiki ou guide court, check-lists par technologie (tirées de la cartographie applicative), exemples « mauvais code / bon code », modèle de pull request avec une check-list sécurité.

👉 Exemples concrets intégrés dans [`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`](12-cours-de-reference/05-pratique-devsecops-php-pentest.md) (PHP/PDO, Bandit, Trivy, CI).

#### C8 — Organiser une veille (juridique, réglementaire, technique)

> *« Évaluer les dernières vulnérabilités connues et les opportunités technologiques, en organisant une veille axée juridique, réglementaire et technique, afin de répondre aux enjeux de sécurité de l'entreprise. »*

**Ce qu'il faut savoir**
- **Veille technique** : **CERT-FR** (avis et alertes), CVE/**NVD**, **CISA KEV** (vulnérabilités activement exploitées), **EPSS** (probabilité d'exploitation), avis des éditeurs, GitHub Security Advisories, OWASP, flux RSS, Feedly, alertes Dependabot.
- **Veille réglementaire et juridique** :
  - **RGPD** et loi Informatique et Libertés, avec les recommandations de la CNIL ;
  - **NIS2**, à suivre selon l'état de sa transposition en France ;
  - **Cyber Resilience Act (CRA)** : exigences de sécurité pour les produits comportant des éléments numériques (signalement des vulnérabilités activement exploitées à partir de septembre 2026, application complète fin 2027). C'est **très pertinent pour un éditeur de logiciel** ;
  - **DORA** (secteur financier) et LPM (OIV) selon le secteur ;
  - Code pénal (art. 323-1 et suivants, atteintes aux STAD).
- **Organiser** la veille : sources choisies selon la **cartographie applicative** (on ne surveille que les technologies réellement utilisées), fréquence, responsable, **qualification** (suis-je concerné ? quelle criticité ?), diffusion (bulletin, alerte), et **action** (ticket de correction).
- **Opportunités technologiques** : nouveaux outils (SAST assisté par IA, passkeys/WebAuthn, gestion des secrets…), avec leur intérêt, leur coût et leurs risques.

#### C9 — Analyser les compétences des équipes

> *« Analyser les compétences des équipes en matière de sécurité des applications, au moyen de questionnaires et d'entretiens, afin de concevoir et mettre en place un plan de formation. »*

**Ce qu'il faut savoir**
- Exploiter l'**enquête fournie** : construire une **matrice de compétences** (collaborateurs × thèmes : OWASP Top 10, authentification, cryptographie, gestion des secrets, tests, CI/CD…) avec des niveaux (débutant, intermédiaire, avancé, expert).
- Croiser avec les **résultats d'audit** : les failles récurrentes révèlent des lacunes **réelles**, et pas seulement **déclarées**.
- Compléter par des **entretiens** ciblés : motivation, contraintes, préférences d'apprentissage.
- En déduire des **groupes de niveau** et des **besoins prioritaires**.

#### C10 — Sensibiliser et former les équipes (plan de formation)

> *« Sensibiliser et former les équipes, à un niveau approprié, aux meilleures pratiques de sécurité, risque et conformité à travers un plan de formation, afin d'améliorer leur niveau de compréhension des problématiques de sécurité informatique. »*

**Ce qu'il faut savoir**
- **Structure d'un plan de formation** : objectifs pédagogiques, publics et niveaux, modules, formats, durée, planning, formateurs, budget, **indicateurs**.
- **Formats** : ateliers pratiques (coder, attaquer, corriger), **labs** (OWASP Juice Shop, WebGoat, DVWA, Root-Me), **CTF** internes, revues de code collectives, e-learning, *lunch & learn*.
- Mettre en place un réseau de **Security Champions** : un développeur référent sécurité par équipe, qui fait le relais au quotidien.
- **Différencier** selon le public : développeurs juniors (bases, OWASP Top 10), développeurs seniors et leads (threat modeling, revue de code), Ops (CI/CD, secrets, conteneurs), managers et chefs de projet (risque, conformité, coût de la non-sécurité).
- **Mesurer l'efficacité** avec le **modèle de Kirkpatrick** (satisfaction, acquis, comportement, résultats) et des indicateurs concrets : baisse des vulnérabilités en SAST ou en audit, délai de correction, taux de participation, scores aux quiz.
- Le lien avec le titre : **évangéliser**, c'est-à-dire donner envie plutôt qu'imposer.

#### C11 — Adapter la formation au handicap (RGAA)

> *« Utiliser le référentiel général d'amélioration de l'accessibilité (RGAA), afin d'adapter la formation interne de la sécurité aux personnes handicapées. »*

**Ce qu'il faut savoir** (compétence souvent oubliée, et facile à valoriser)
- **RGAA** : référentiel français d'accessibilité numérique (version 4.1, 106 critères), fondé sur les **WCAG** du W3C. Il est obligatoire pour les organismes publics et pour certaines entreprises.
- Ses 4 principes : **perceptible, utilisable, compréhensible, robuste**.
- **Appliqué aux supports de formation** : contrastes suffisants, textes alternatifs sur les images et schémas, **sous-titres et transcriptions** des vidéos, navigation au clavier, documents structurés (titres, PDF accessibles), pas d'information transmise uniquement par la couleur, labs compatibles avec les lecteurs d'écran, durées adaptables, choix entre présentiel et distanciel.
- **Organisation** : recueillir les besoins (en lien avec le référent handicap), et prévoir des aménagements (temps majoré, formats alternatifs).

### 3.4 Ce que le jury attend probablement (BC02)

- [ ] Une **lecture des données d'entrée** : synthèse de l'enquête, de la cartographie et des audits
- [ ] Une **politique de sécurité applicative** (ou un extrait de PSSI) adaptée à l'entreprise, avec ses acteurs et sa gouvernance (C6)
- [ ] Un **référentiel développeur sécurité** : principes Security by Design, S-SDLC, règles, outils, protocoles de tests (C7)
- [ ] Un **dispositif de veille** : sources, fréquence, circuit de traitement, exemples (C8)
- [ ] Une **matrice de compétences** issue de l'enquête (C9)
- [ ] Un **plan de formation** détaillé avec des **ateliers Security by Design**, un planning et des indicateurs (C10)
- [ ] Les **adaptations RGAA** des formations (C11)

---

## 4. Le lien entre les deux blocs

**Flux logique :**
- Analyse de risque EBIOS RM (C2) -> Rapport + écarts (C3)
- Rapport + écarts (C3) -> Plan d'action (C4)
- Plan d'action (C4) -> Préparation CSPN (C5)
- Rapport + écarts (C3) -> BC02 · Politique sécurité applicative (C6)
- BC02 · Politique sécurité applicative (C6) -> Référentiel développeur sécurité (C7)
- Veille (C8) -> Référentiel développeur sécurité (C7)
- Référentiel développeur sécurité (C7) -> Plan de formation + ateliers (C10)

Le BC01 **constate et corrige** ; le BC02 **empêche que les problèmes reviennent**, par la politique, le référentiel, la veille et la formation. Les mesures **organisationnelles préventives** du plan d'action (C4) sont précisément le contenu du BC02.

---

## 5. Ce que j'ai déjà dans mes cours (à réutiliser)

| Dossier | Apport | Bloc |
|---|---|---|
| [`12-cours-de-reference/01-methodologie-audit.md`](12-cours-de-reference/01-methodologie-audit.md) | Étapes d'audit, périmètre, boîte noire/grise/blanche, ANSSI, outils (Nessus, Burp), rapport | **BC01** (C1, C3, C4) |
| [`12-cours-de-reference/02-ebios-rm-metaltech.md`](12-cours-de-reference/02-ebios-rm-metaltech.md) | **EBIOS RM** ateliers 1 à 4, cas MetalTech | **BC01** (C2) |
| [`12-cours-de-reference/03-strategie-si-normes-pca-pra.md`](12-cours-de-reference/03-strategie-si-normes-pca-pra.md) | Gouvernance, ISO 27001, RGPD, gestion des non-conformités (audit, revue de code, tests), PCA/PRA | BC01 (C3, C5) et BC02 (C6) |
| [`12-cours-de-reference/04-remediation-et-legislation.md`](12-cours-de-reference/04-remediation-et-legislation.md) | Contexte cyber en France, menace, stratégie, crise | BC02 (C8, veille juridique) |
| [`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`](12-cours-de-reference/05-pratique-devsecops-php-pentest.md) | Code sécurisé PHP/PDO, DevSecOps (Bandit/Trivy), rapport pentest SQLi | BC01 (C2, C3) et BC02 (C7) |

**À combler** (absent de mes dossiers actuels) : la **CSPN** et la cible de sécurité, les ateliers **4 et 5 d'EBIOS RM**, **OWASP SAMM / ASVS**, le **plan de formation** (matrice de compétences, Kirkpatrick), le **RGAA**, et la veille **CRA / NIS2**.

---

## 6. Structure complète de ce dossier de préparation

1. [`README.md`](README.md) : guide d'utilisation, plan de révision express et correspondance avec les cours de référence intégrés.
2. [`01-fiches-BC01/`](01-fiches-BC01/) : synthèse EBIOS RM (5 ateliers) + une fiche par compétence C1 à C5 (dont CSPN et cible de sécurité).
3. [`02-fiches-BC02/`](02-fiches-BC02/) : une fiche par compétence C6 à C11 (dont matrice de compétences, Kirkpatrick et RGAA).
4. [`03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md`](03-cas-pratique-BC01/cas-blanc-bc01-cspn-ebios.md) : cas blanc complet BC01 (plan d'audit → EBIOS RM → rapport → plan d'action → feuille de route CSPN).
5. [`04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md`](04-cas-pratique-BC02/cas-blanc-bc02-politique-formation.md) : cas blanc complet BC02 (enquête, cartographie, audits → politique → référentiel → veille → plan de formation → RGAA).
6. [`05-questions-jury.md`](05-questions-jury.md) : banque de questions probables du jury (BC01, BC02 et transversales) avec réponses courtes.

---

## Sources

- France Compétences — fiche **RNCP37173** : <https://www.francecompetences.fr/recherche/rncp/37173/> (consultée le 09/12/2026, source principale de toutes les citations)
- ANSSI — CSPN : <https://cyber.gouv.fr/produits-certifies> · EBIOS Risk Manager : <https://cyber.gouv.fr/la-methode-ebios-risk-manager> · PASSI : <https://cyber.gouv.fr/prestataires-daudit-de-la-securite-des-systemes-dinformation-passi>
- OWASP — Top 10, ASVS, WSTG, SAMM, Cheat Sheets : <https://owasp.org/>
- RGAA : <https://accessibilite.numerique.gouv.fr/>

---

# Lexique technique complet — BC01 & BC02 (RNCP37173)

> **Usage :** glossaire de référence pour les révisions, la rédaction des livrables et la soutenance orale devant le jury.  
> Regroupe tous les termes techniques, acronymes, normes, lois et outils mobilisés dans **BC01** (Audit, Risques, CSPN) et **BC02** (Politique, Security by Design, Veille, Formation, RGAA).

---

## 1. Audit de sécurité & Méthodologie (BC01)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Analyse d'écarts (*Gap Analysis*)** | Comparaison structurée entre l'état réel observé lors de l'audit et les exigences d'un référentiel (ANSSI, ISO 27001, OWASP, CSPN). | Classer chaque contrôle en *Conforme / Partiellement conforme / Non conforme* (C3). |
| **Audit de conformité** | Évaluation vérifiant le respect d'exigences précises issues de normes, lois ou référentiels. | Vérifier la conformité RGPD, ISO 27001 ou Cible de sécurité CSPN. |
| **Audit externe** | Audit confié à un prestataire indépendant (idéalement qualifié **PASSI**), garantissant impartialité et crédibilité auprès de tiers. | Pré-audit avant passage devant un CESTI pour la CSPN. |
| **Audit interne** | Audit conduit par des équipes appartenant à l'organisation (bonne connaissance du SI, coût moindre, mais indépendance limitée). | Suivi trimestriel de la posture de sécurité. |
| **Audit technique de sécurité** | Évaluation approfondie, méthodique, encadrée et documentée des mécanismes techniques de protection d'un SI (ne se résume pas à un scan automatisé). | Audit d'une application web + API + configuration serveur (C1–C3). |
| **Boîte blanche (*White Box*)** | Approche d'audit avec connaissance **complète** du système (architecture, configurations, code source). Maximise l'exhaustivité. | Revue de code source sur les modules d'authentification et de signature. |
| **Boîte grise (*Grey Box*)** | Approche d'audit avec connaissance **partielle** (comptes utilisateurs, schéma global). Meilleur compromis réalisme/efficacité. | Test d'une application avec un compte client standard pour chercher des IDOR. |
| **Boîte noire (*Black Box*)** | Approche d'audit **sans aucune information préalable**, simulant un attaquant externe réel. | Évaluation de la surface d'attaque exposée sur Internet. |
| **Cause racine (*Root Cause*)** | Origine profonde (technique ou organisationnelle) ayant permis l'apparition d'une vulnérabilité, au-delà du simple symptôme. | Symptôme : SQLi · Cause racine : concaténation SQL + absence de revue de code et de SAST. |
| **Convention d'audit** | Document contractuel signé avant le démarrage qui fixe le périmètre, les règles d'engagement, les horaires, la confidentialité et l'autorisation légale. | Indispensable vis-à-vis de l'art. 323-1 du Code pénal (STAD). |
| **Faux négatif** | Vulnérabilité bien réelle mais **non détectée** par un scanner ou un test. | Un scanner rate une faille de logique métier ou un IDOR. |
| **Faux positif** | Alerte remontée par un outil qui **ne correspond pas à une faille réelle** après vérification manuelle. | D'où la nécessité de qualifier humainement les sorties Nessus/Trivy. |
| **Kill Switch (Arrêt d'urgence)** | Procédure convenue avant l'audit permettant d'interrompre immédiatement les tests en cas d'incident ou de dégradation de service. | Contact d'astreinte 24/7 mentionné dans le plan d'audit (C1). |
| **PASSI** | *Prestataire d'Audit de la Sécurité des Systèmes d'Information* **qualifié par l'ANSSI** (5 portées : architecture, configuration, code source, pentest, organisationnel/physique). | Recommander un PASSI pour un audit à blanc avant la CSPN. |
| **Pentest (*Penetration Testing*)** | Test d'intrusion consistant à tenter d'exploiter des vulnérabilités de manière contrôlée afin d'en prouver l'exploitabilité et l'impact réel. | Prouver qu'une SQLi permet de lire la table `users` sans altérer les données. |
| **Périmètre d'audit** | Liste explicite et validée par écrit de ce qui est **inclus** et **exclu** de l'audit (URLs, IP, dépôts, environnements). | Préproduction incluse, production et hébergeur cloud exclus. |
| **PoC (*Proof of Concept*)** | Preuve technique reproductible démontrant qu'une vulnérabilité est réellement exploitable (requête HTTP, capture, payload). | Requête Burp Suite démontrant le contournement d'authentification. |
| **Reconnaissance active** | Collecte d'informations impliquant une interaction directe avec la cible (scan de ports, requêtes, bannières). | Scan Nmap ou énumération de endpoints dans le périmètre autorisé. |
| **Reconnaissance passive (OSINT)** | Collecte d'informations accessibles publiquement **sans interaction directe** avec les systèmes ciblés. | Consultation DNS, certificats TLS, offres d'emploi, dépôts publics. |
| **Revue de code (*Code Review*)** | Examen systématique du code source (par les pairs, un expert sécurité ou un outil) pour détecter failles, bugs et écarts aux bonnes pratiques. | Obligatoire sur chaque Pull Request avant fusion sur `main`. |

---

## 2. Analyse de risques & EBIOS RM (BC01)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Bien Support (BS)** | Composant technique, physique ou organisationnel sur lequel repose une valeur métier. | Serveur PostgreSQL, API REST, automate Siemens S7, conteneur Docker. |
| **CISA KEV** | *Known Exploited Vulnerabilities* — catalogue tenu par la CISA listant les CVE **activement exploitées** dans le monde réel. | Critère de priorisation P1 immédiate. |
| **CVE** | *Common Vulnerabilities and Exposures* — identifiant unique mondial attribué à une vulnérabilité publique connue (ex. `CVE-2024-XXXX`). | Suivi dans les rapports Trivy, Nessus et la veille CERT-FR. |
| **CVSS** | *Common Vulnerability Scoring System* — score normalisé de **0 à 10** mesurant la gravité technique intrinsèque d'une vulnérabilité (Critique ≥ 9.0, Élevée 7.0–8.9, Moyenne 4.0–6.9). | À croiser avec l'exposition réelle et EPSS pour prioriser. |
| **CWE** | *Common Weakness Enumeration* — classification des **types** de faiblesses logicielles (ex. `CWE-89` Injection SQL, `CWE-79` XSS, `CWE-639` IDOR). | Utilisé dans les fiches de vulnérabilités (C3). |
| **DICT / DICP** | Critères fondamentaux de sécurité : **D**isponibilité, **I**ntégrité, **C**onfidentialité, **T**raçabilité (ou **P**reuve). | Permet de qualifier l'impact d'un Événement Redouté. |
| **EBIOS RM** | *Expression des Besoins et Identification des Objectifs de Sécurité — Risk Manager*. Méthode d'analyse de risques de l'**ANSSI** en **5 ateliers**. | Méthode de référence pour préparer une CSPN (BC01). |
| **EPSS** | *Exploit Prediction Scoring System* — probabilité (0 à 100 %) qu'une CVE soit exploitée dans les 30 prochains jours. | Complète le CVSS : CVSS dit *« grave »*, EPSS dit *« probable »*. |
| **Événement Élémentaire (EE)** | Étape technique concrète d'un scénario opérationnel (Atelier 4 EBIOS RM), structurée en 4 phases : *Connaître, Rentrer, Trouver, Exploiter*. | `EE.1` : exploitation SQLi sur `/legacy/search.php`. |
| **Événement Redouté (ER)** | Atteinte à une valeur métier (perte de D, I, C ou T) et ses conséquences métier, coté en **Gravité (1 à 4)**. | Exfiltration de la base patients (Gravité 4 — Critique). |
| **MCO / MCS** | **Maintien en Condition Opérationnelle** / **en Condition de Sécurité** : mises à jour, correctifs, gestion de l'obsolescence. | Évalué dans le socle de sécurité (Atelier 1b). |
| **Menace** | Cause potentielle d'un incident indésirable susceptible de nuire à un système ou une organisation (ex. un attaquant, un ransomware). | *Vulnérabilité* = faiblesse ; *Menace* = qui l'exploite ; *Risque* = probabilité × impact. |
| **Objectif Visé (OV)** | But final poursuivi par une Source de Risque (gain financier, sabotage, espionnage, déstabilisation). | Extorsion par vol de données de santé. |
| **Risque résiduel** | Risque qui subsiste **après** la mise en œuvre des mesures de sécurité et qui doit être formellement accepté par la direction (Atelier 5 EBIOS RM). | Vraisemblance ramenée de 4/4 à 1/4 après correctifs. |
| **Socle de sécurité** | Niveau d'application des règles d'hygiène et référentiels de base dans l'organisation (Atelier 1b EBIOS RM). | Score de 0 à 3 sur l'authentification, le MCO, les sauvegardes, les accès privilégiés. |
| **Source de Risque (SR)** | Acteur susceptible de déclencher une attaque (Opportuniste, Espion, Vengeur, Idéologue), coté en **Motivation (1–4)** et **Ressources (1–4)**. | Groupe cybercriminel structuré (Motivation 3, Ressources 3). |
| **STRIDE** | Méthode de *threat modeling* applicatif : **S**poofing, **T**ampering, **R**epudiation, **I**nformation Disclosure, **D**enial of Service, **E**levation of Privilege. | Utilisée en conception *Security by Design* (C7 / C10). |
| **Surface d'attaque** | Ensemble des points d'entrée exposés par lesquels un attaquant peut interagir avec un système (URLs, API, ports, comptes, dépendances). | Objectif : la réduire au strict minimum. |
| **Valeur Métier (VM)** | Information, processus ou savoir-faire essentiel dont la perte met l'organisation en danger (Atelier 1 EBIOS RM). | Dossiers médicaux, chaîne de production, plans CAO. |

---

## 3. Certifications, Qualifications & Normes (BC01 & BC02)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Accréditation** | Reconnaissance officielle de la compétence et de l'impartialité d'un **organisme évaluateur** (en France par le **COFRAC**). | Ne pas confondre avec *certification* ou *qualification*. |
| **ANSSI** | *Agence Nationale de la Sécurité des Systèmes d'Information* — autorité nationale française en cybersécurité (guides, CSPN, PASSI, CERT-FR). | Référence centrale des deux blocs BC01 et BC02. |
| **Certification** | Attestation par un tiers indépendant qu'un **produit** (CSPN, Critères Communs) ou un **SMSI** (ISO 27001) respecte un référentiel. | CSPN pour une application, ISO 27001 pour l'entreprise. |
| **CERT-FR** | Centre gouvernemental de veille, d'alerte et de réponse aux attaques informatiques (rattaché à l'ANSSI). | Source n° 1 de la veille vulnérabilités en France (C8). |
| **CESTI** | *Centre d'Évaluation de la Sécurité des Technologies de l'Information* — laboratoire indépendant agréé par l'ANSSI qui réalise les évaluations **CSPN** et Critères Communs. | L'évaluateur technique final dans la feuille de route C5. |
| **Cible de sécurité (*Security Target*)** | Document fondateur d'une certification CSPN décrivant la TOE, son environnement, les biens sensibles, les menaces (issues d'EBIOS RM), les hypothèses et les fonctions de sécurité. | Livrable clé à préparer dans la compétence C5. |
| **Critères Communs (ISO/IEC 15408)** | Norme internationale de certification de produits IT (niveaux EAL1 à EAL7), plus lourde et coûteuse que la CSPN mais reconnue à l'international. | À citer en comparaison de la CSPN. |
| **CSPN** | *Certification de Sécurité de Premier Niveau* — certification française (ANSSI) d'un **produit** évalué par un CESTI en temps et coût contraints (~25 j/h). | Cœur de l'épreuve BC01. |
| **DdA / SoA** | *Déclaration d'Applicabilité* (*Statement of Applicability*) — document obligatoire ISO 27001 justifiant quelles mesures de l'Annexe A sont appliquées ou exclues. | À mentionner si le jury interroge sur ISO 27001. |
| **ISO/IEC 27001** | Norme internationale spécifiant les exigences pour établir, mettre en œuvre et améliorer un **SMSI** (organisation). | Complémentaire à la CSPN (produit). |
| **ISO/IEC 27002** | Catalogue de **93 mesures** de sécurité accompagnant ISO 27001 (dont **§ 8.25 à 8.31** dédiés au développement sécurisé). | Socle pour bâtir la PSSI applicative (C6). |
| **ISO/IEC 27005** | Norme internationale fournissant des lignes directrices pour la gestion des risques en sécurité de l'information (compatible avec EBIOS RM). | À comparer avec EBIOS RM devant le jury. |
| **ISO 38500** | Norme de gouvernance des technologies de l'information (6 principes : Responsabilité, Stratégie, Acquisition, Performance, Conformité, Comportement humain). | Vue dans `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 2). |
| **OWASP ASVS** | *Application Security Verification Standard* — liste d'exigences de sécurité applicative vérifiables en 3 niveaux (L1 basique, L2 standard, L3 critique). | Base d'audit (C1/C3) et d'exigences projet (C7). |
| **OWASP SAMM** | *Software Assurance Maturity Model* — modèle permettant de mesurer et faire progresser la maturité de la sécurité logicielle d'une organisation. | Pilotage de la politique applicative (C6). |
| **OWASP WSTG** | *Web Security Testing Guide* — guide méthodologique complet pour tester la sécurité des applications web. | Référentiel d'exécution de tests (C1/C2). |
| **Qualification** | Recommandation officielle de l'**ANSSI** attestant de la robustesse d'un produit ou de la compétence d'un prestataire (ex. PASSI, PRIS, SecNumCloud). | Ne pas confondre avec *certification*. |
| **RGS** | *Référentiel Général de Sécurité* — cadre réglementaire français (ANSSI) fixant les règles de sécurité (notamment cryptographie et signature) pour les échanges électroniques. | Référence crypto pour la CSPN. |
| **SMSI** | *Système de Management de la Sécurité de l'Information* — dispositif global de pilotage de la sécurité basé sur l'amélioration continue (ISO 27001). | Piloté selon la roue de Deming (PDCA). |
| **TOE (*Target of Evaluation*)** | Périmètre exact du **produit** (nom, version, composants) soumis à une évaluation CSPN ou Critères Communs. | Ex. *MedVault Sign v2.5*. |

---

## 4. Cadre légal & Réglementaire (BC01 & BC02)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **CNIL** | *Commission Nationale de l'Informatique et des Libertés* — autorité française de contrôle du RGPD. | Destinataire des notifications de violation de données sous **72 h**. |
| **CRA (*Cyber Resilience Act*)** | Règlement européen imposant des exigences de cybersécurité (*Security by Design*, **SBOM**, gestion des failles, signalement 24 h) aux produits comportant des éléments numériques. | Incontournable en veille C8 pour tout éditeur logiciel (signalement dès sept. 2026, complet fin 2027). |
| **DORA** | *Digital Operational Resilience Act* — règlement européen sur la résilience opérationnelle numérique du secteur financier. | À citer en veille C8 si contexte bancaire/assurance. |
| **DPO** | *Data Protection Officer* (Délégué à la Protection des Données) — pilote la conformité RGPD dans l'organisation. | Acteur clé à associer à la PSSI (C6) et à la veille juridique (C8). |
| **LPM** | *Loi de Programmation Militaire* — impose aux **OIV** (Opérateurs d'Importance Vitale) des règles strictes de cybersécurité contrôlées par l'ANSSI. | Vue dans `Remédiation-et-législation ch.1`. |
| **NIS / NIS2** | Directives européennes (*Network and Information Security*) renforçant les exigences de cybersécurité, de gestion des risques et de notification (**24 h / 72 h**) pour les Entités Essentielles et Importantes. | Cité dans C1, C6 et C8. |
| **RGPD** | *Règlement Général sur la Protection des Données* (UE 2016/679) — protège les données personnelles (**art. 25** *Privacy by Design*, **art. 32** sécurité, **art. 33** notification 72 h, sanctions jusqu'à 20 M€ ou 4 % du CA). | Présent dans tous les audits traitant des données personnelles. |
| **STAD** | *Système de Traitement Automatisé de Données* — terme juridique du Code pénal (**art. 323-1 à 323-8**) réprimant l'accès, le maintien frauduleux ou l'entrave sans autorisation. | Justifie l'autorisation écrite obligatoire avant tout audit/pentest. |

---

## 5. Vulnérabilités applicatives & Protections (BC01 & BC02)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Argon2id / bcrypt** | Algorithmes de hachage cryptographique lents et salés recommandés pour stocker les mots de passe (contrairement à MD5/SHA1 obsolètes). | Exigence du référentiel C7 et reco ANSSI. |
| **CSRF** | *Cross-Site Request Forgery* — attaque forçant un utilisateur authentifié à exécuter une action non désirée à son insu. | Protection : jetons anti-CSRF (natif Symfony) + cookie `SameSite`. |
| **CSP** | *Content-Security-Policy* — en-tête HTTP restreignant les sources de scripts/ressources autorisées par le navigateur pour limiter l'impact des XSS. | Mesure de défense en profondeur (C7). |
| **HSTS** | *HTTP Strict Transport Security* — en-tête HTTP imposant au navigateur de n'utiliser que HTTPS. | Vérifié lors de l'audit de configuration web. |
| **IDOR** | *Insecure Direct Object Reference* — faille de contrôle d'accès (OWASP A01) permettant d'accéder aux données d'un autre utilisateur en modifiant un identifiant (ex. `/api/records/124`). | Protection : vérification côté serveur de la propriété de l'objet (Voters). |
| **Injection SQL (SQLi)** | Faille (OWASP A03, CWE-89) permettant d'injecter du code SQL dans une requête mal construite par concaténation. | Protection : **requêtes préparées** (PDO / ORM Doctrine). |
| **MFA** | *Multi-Factor Authentication* — authentification combinant au moins deux facteurs distincts (ce que je sais, ce que je possède, ce que je suis). | Obligatoire pour tous les comptes d'administration (reco ANSSI). |
| **RBAC** | *Role-Based Access Control* — gestion des autorisations basée sur les rôles métier plutôt que par utilisateur isolé. | Facilite l'application du moindre privilège. |
| **SSRF** | *Server-Side Request Forgery* — faille (OWASP A10) forçant le serveur à émettre des requêtes vers des ressources internes non exposées (ex. métadonnées cloud). | Protection : liste blanche de domaines autorisés. |
| **XSS** | *Cross-Site Scripting* — injection de code JavaScript malveillant exécuté dans le navigateur de la victime (vol de session, défiguration). | Protection : échappement contextuel automatique (Twig/React) + CSP + cookies `HttpOnly`. |

---

## 6. DevSecOps, Architecture & Outils (BC01 & BC02)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Bandit** | Outil **SAST** open source analysant le code source **Python** pour détecter des failles de sécurité. | Utilisé dans ton projet `12-cours-de-reference/05-pratique-devsecops-php-pentest.md`. |
| **Burp Suite** | Proxy d'interception et suite de tests dédiée à l'audit approfondi et manuel des **applications web et API**. | Outil clé vu dans `Méthodologie-Audit ch.5`. |
| **CI/CD** | *Continuous Integration / Continuous Deployment* — chaîne automatisée de build, tests et déploiement logiciel. | Support des *security gates* (SAST/SCA/DAST). |
| **DAST** | *Dynamic Application Security Testing* — analyse de sécurité « boîte noire » testant une application **en cours d'exécution** de l'extérieur (ex. OWASP ZAP, Burp). | Exécuté sur préproduction avant mise en production. |
| **Défense en profondeur** | Principe consistant à empiler plusieurs barrières de sécurité indépendantes afin qu'une seule défaillance ne compromette pas le système. | Validation front + back + requêtes préparées + compte BDD restreint. |
| **Fail Secure (Échec sécurisé)** | Principe de conception garantissant qu'en cas d'erreur ou de panne, le système refuse l'accès et ne divulgue pas d'informations techniques. | Pas de *stack trace* affichée en production. |
| **Moindre privilège** | Principe n'accordant à chaque utilisateur, compte applicatif ou service que les droits strictement nécessaires à sa fonction. | Compte BDD applicatif sans droits `SUPERUSER`/`DROP`. |
| **Nessus** | Scanner de vulnérabilités orienté **systèmes, réseaux et infrastructures** (CVE connues, versions obsolètes, configurations). | Complémentaire à Burp Suite (`Méthodologie-Audit ch.5`). |
| **OWASP ZAP** | Outil open source **DAST** permettant de scanner et tester automatiquement des applications web (facile à intégrer en CI/CD). | Utilisé en préproduction et en audit web. |
| **Privacy by Design** | Intégration de la protection des données personnelles dès la conception (minimisation, chiffrement, anonymisation — RGPD art. 25). | Pendant RGPD du *Security by Design*. |
| **SAST** | *Static Application Security Testing* — analyse automatisée du **code source sans l'exécuter** (ex. Semgrep, Bandit, SonarQube). | Intégré dès chaque Pull Request en CI. |
| **SBOM** | *Software Bill of Materials* — inventaire exhaustif et structuré de tous les composants et librairies tiers embarqués dans une application. | Indispensable pour filtrer la veille CVE (C8) et répondre au CRA. |
| **SCA** | *Software Composition Analysis* — analyse des **dépendances tierces et images conteneurs** pour détecter les CVE connues et licences (ex. Trivy, Dependabot). | Bloque l'utilisation de librairies vulnérables en CI. |
| **Security by Design** | Intégration de la sécurité dès les phases d'exigences et de conception (*Shift Left*), plutôt qu'en correctif de fin de projet. | Fil rouge de tout le titre RNCP37173 et cœur du BC02. |
| **Security Gate** | Seuil de contrôle automatisé dans un pipeline CI/CD bloquant une fusion ou un déploiement si une vulnérabilité critique/haute est détectée. | Déploiement progressif : mode *warning* puis mode bloquant. |
| **Shift Left** | Approche consistant à déplacer les contrôles et tests de sécurité le plus tôt possible (« vers la gauche ») dans le cycle de développement. | Corriger en conception coûte 10 à 100 fois moins cher qu'en prod. |
| **SIEM** | *Security Information and Event Management* — plateforme de centralisation, corrélation et alerte sur les journaux (logs) de sécurité. | Détection d'exfiltration ou de brute-force. |
| **S-SDLC** | *Secure Software Development Life Cycle* — cycle de développement intégrant des pratiques de sécurité à chaque étape (Exigences → Conception → Code → Tests → Déploiement → Maintenance). | Structure du référentiel développeur (C7). |
| **Trivy** | Outil **SCA** open source analysant les images Docker, dépendances applicatives et fichiers IaC pour détecter les CVE et erreurs de config. | Utilisé dans ton projet `12-cours-de-reference/05-pratique-devsecops-php-pentest.md`. |
| **WAF** | *Web Application Firewall* — pare-feu applicatif filtrant le trafic HTTP(S) pour bloquer les attaques web courantes (mesure compensatoire, ne remplace pas la correction du code). | Utile en mesure temporaire lors d'une dérogation. |

---

## 7. Gouvernance, Continuité, Formation & Accessibilité (BC02)

| Terme / Acronyme | Définition précise | Exemple / Usage en examen |
|---|---|---|
| **Abuse Case** | Scénario décrivant comment un attaquant pourrait détourner une fonctionnalité légitime (pendant sécurité de la *user story*). | À rédiger avec les PO et Leads lors des ateliers *Security by Design*. |
| **Kirkpatrick (Modèle de)** | Méthode d'évaluation de l'efficacité d'une formation sur **4 niveaux** : 1. Réaction, 2. Apprentissage, 3. Comportement, 4. Résultats. | Incontournable pour mesurer le ROI du plan de formation (C10). |
| **KPI** | *Key Performance Indicator* — indicateur clé chiffré permettant de piloter l'efficacité d'une politique, d'un plan d'action ou d'une formation. | Ex. baisse de 70 % des failles critiques, MTTR < 48 h, > 90 % formés. |
| **MTTR** | *Mean Time To Remediate* — délai moyen nécessaire pour corriger une vulnérabilité après sa détection. | KPI phare de suivi des SLA de la PSSI (C6) et de C10. |
| **PCA / PRA** | **Plan de Continuité d'Activité** (maintenir l'activité pendant une crise) / **Plan de Reprise d'Activité** (restaurer les systèmes après un sinistre). | Vus en détail dans `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 6). |
| **PDCA (Roue de Deming)** | Boucle d'amélioration continue en 4 temps : **P**lan (Planifier), **D**o (Déployer), **C**heck (Contrôler), **A**ct (Ajuster). | Cycle de vie d'ISO 27001 et de la PSSI (C6). |
| **PSSI** | *Politique de Sécurité des Systèmes d'Information* — document stratégique validé par la direction fixant enjeux, principes, règles et responsabilités. | Socle de la compétence C6. |
| **RGAA 4.1** | *Référentiel Général d'Amélioration de l'Accessibilité* — référentiel français (106 critères, basé sur **WCAG 2.1 AA**) garantissant l'accessibilité numérique aux personnes en situation de handicap. | Compétence **C11** (principes **POUR** : Perceptible, Utilisable, Compréhensible, Robuste). |
| **Security Champion** | Développeur volontaire au sein d'une équipe produit servant de relais sécurité au quotidien (revues de code, *threat modeling*, veille), avec du temps officiellement dédié. | Levier n° 1 pour pérenniser la culture sécurité (C10). |
| **SLA** | *Service Level Agreement* — engagement de délai (ici : délai maximal de correction d'une vulnérabilité selon sa criticité). | Critique < 48 h, Élevée < 7 j, Moyenne < 30 j, Faible < 90 j. |
| **WCAG** | *Web Content Accessibility Guidelines* — standards internationaux du W3C sur lesquels repose le **RGAA** français. | 4 principes : Perceptible, Utilisable, Compréhensible, Robuste. |
