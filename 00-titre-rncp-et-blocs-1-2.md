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

```mermaid
flowchart LR
  A["BC01 · Plan d'audit (C1)"] --> B["Analyse de risque EBIOS RM (C2)"]
  B --> C["Rapport + écarts (C3)"]
  C --> D["Plan d'action (C4)"]
  D --> E["Préparation CSPN (C5)"]
  C --> F["BC02 · Politique sécurité applicative (C6)"]
  F --> G["Référentiel développeur sécurité (C7)"]
  H["Veille (C8)"] --> F
  H --> G
  I["Analyse des compétences (C9)"] --> J["Plan de formation + ateliers (C10)"]
  G --> J
  K["RGAA (C11)"] --> J
```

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
