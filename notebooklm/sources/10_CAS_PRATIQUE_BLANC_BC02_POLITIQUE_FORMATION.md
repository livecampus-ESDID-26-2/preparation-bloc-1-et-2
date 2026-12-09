# SOURCE 10 — Cas pratique complet BC02 : Politique de sécurisation, Référentiel, Veille & Formation (MedVault)

---

# Cas pratique blanc BC02 — Politique de sécurisation & Formation Security by Design

> **Objectif de ce fichier :** modèle complet, de bout en bout, aligné sur l'énoncé officiel du **BC02** (*« Étude de cas portant sur une entreprise qui souhaite former ses développeurs à travers des ateliers de développements sécurisés et notamment sur le Security by Design. Le candidat dispose des résultats d'une enquête pour connaître le niveau de chacun des collaborateurs, la cartographie des applications du SI et les résultats des audits de sécurité et des actions mises en place par l'entreprise »*).  
> Ce cas est volontairement la **suite logique du cas BC01 (MedVault SAS)** pour montrer la cohérence complète entre les deux blocs.

---

## 0. Synthèse des 3 données d'entrée du sujet

### 1) Cartographie des applications du SI
| Application | Criticité | Exposition | Stack technique | Données |
|---|---|---|---|---|
| **MedVault Sign** (portail + API) | **Critique (N1)** | Internet | React, PHP 8.2 / Symfony + module legacy, PostgreSQL, Docker | Données de santé (RGPD art. 9) |
| **MedVault Mobile** | **Critique (N1)** | Internet (API) | React Native / TypeScript | Tokens, dossiers patients |
| **Intranet RH & Facturation** | **Sensible (N2)** | Interne (VPN) | PHP / Laravel, MySQL | Données RH, factures |
| **Site vitrine & Blog** | **Standard (N3)** | Internet | WordPress (Docker) | Données publiques |

### 2) Résultats des audits passés & actions déjà en place
- **Failles récurrentes constatées :** injection SQL dans le module legacy, contrôle d'accès défaillant (IDOR) sur l'API, secrets trouvés dans un dépôt Git, 12 CVE critiques dans les images Docker (`Trivy`), absence de MFA sur l'admin.
- **Déjà en place :** début de migration vers Symfony, TLS 1.3 actif, sauvegardes quotidiennes chiffrées. **Manque :** politique formalisée, règles de codage communes, CI/CD sécurité bloquante, veille structurée, formation.

### 3) Résultats de l'enquête de niveau (15 personnes : 12 devs, 2 DevOps, 1 PO)
- **70 %** n'ont jamais suivi de formation en sécurité applicative ;
- **85 %** connaissent le nom « OWASP » mais ne savent pas citer plus de 3 risques ou les prévenir par conception ;
- **40 %** des devs déclarent maîtriser les injections SQL *(contredit par l'audit !)* ;
- **1 développeur** a signalé un handicap visuel (malvoyance nécessitant lecteur d'écran / forts contrastes) et **1 développeuse** est malentendante ;
- **3 profils seniors** se disent très intéressés pour devenir référents sécurité.

---

## 1. Politique de Sécurité des Applications (Compétence C6)

### 1.1 Gouvernance et parties prenantes
Co-construite avec la **Direction générale** (sponsor et validation), le **CTO / DSI**, le **RSSI**, le **DPO** (RGPD art. 25 & 32), les **Lead Devs / DevOps**, le **Product Owner** et les **RH** (plan de formation et référent handicap).

### 1.2 Règles clés (adaptées à la classification N1 / N2 / N3)

| Domaine | Règle obligatoire (PSSI applicative — alignée ISO 27002 § 8.25–8.31 & ANSSI) |
|---|---|
| **Conception (*Security by Design*)** | Toute nouvelle fonctionnalité sur une application **N1** fait l'objet d'une revue d'architecture et d'un *threat modeling* (**STRIDE**) avant le premier commit |
| **Développement** | Respect obligatoire du **Référentiel Développeur Sécurité (C7)** ; interdiction stricte de committer des secrets ; revue de code par au moins 1 pair obligatoire |
| **Tests & Go/No-Go MEP** | Pipeline CI/CD avec **SAST + SCA bloquants** sur Critique/Haute ; scan **DAST** avant MEP sur N1 ; **pentest annuel** sur toutes les applications N1 |
| **Gestion des vulnérabilités (SLA)** | Critique : **< 48 h** · Élevée : **< 7 jours** · Moyenne : **< 30 jours** · Faible : **< 90 jours** |
| **Accès & Environnements** | Séparation stricte Dev / Préprod / Prod (données anonymisées hors prod) ; **MFA obligatoire** pour tous les accès admin, Git et Cloud ; principe du **moindre privilège** |
| **Continuité & Résilience** | Intégration des applications N1/N2 dans le **PCA / PRA** (`Stratégie-SI ch.6`), tests de restauration semestriels |
| **Exceptions & Cycle de vie** | Toute dérogation est temporaire (< 30 j), documentée avec mesure compensatoire et signée par le RSSI + CTO ; revue annuelle de la politique (**PDCA**) et suivi de maturité via **OWASP SAMM** |

---

## 2. Référentiel « Développeur Sécurité » (Compétence C7)

Publié sur un **wiki interne versionné sous Git**, organisé selon la stack réelle de la cartographie (PHP/Symfony, React/TS, Docker).

### 2.1 Règles de codage *Security by Design* (exemples ciblés sur nos audits)
- **Injections (SQLi / XSS)** :
  - *PHP/Symfony* : ORM Doctrine ou **PDO requêtes préparées** obligatoires ; échappement automatique **Twig** ; interdiction de `|raw` sans validation stricte ;
  - *React* : interdiction de `dangerouslySetInnerHTML` sans assainissement (DOMPurify).
- **Contrôle d'accès (anti-IDOR)** : vérification systématique côté serveur par **Voters Symfony** sur l'objet demandé (`owner / clinic`), jamais uniquement côté front.
- **Authentification & Sessions** : hachage **Argon2id**, cookies `HttpOnly; Secure; SameSite=Strict`, expiration courte des JWT + rotation des refresh tokens.
- **Gestion des secrets** : variables d'environnement / gestionnaire de secrets (Vault / secrets CI), hook *pre-commit* **Gitleaks**.
- **Gestion des erreurs & Logs** : jamais de stack trace en production (*Fail Secure*) ; journalisation des événements de sécurité sans loguer de mots de passe ni de données médicales.

### 2.2 Protocoles de développement et de tests (S-SDLC)

| Étape | Contrôle / Outil | Règle d'acceptation |
|---|---|---|
| **Local (pre-commit)** | `Gitleaks` + `PHPStan` / `ESLint` | Bloquant si secret détecté |
| **Pull Request** | **Check-list sécurité PR** (6 points) + **Semgrep** (SAST) + **Trivy / `composer audit` / `npm audit`** (SCA) | 1 approbation pair + 0 faille Critique/Haute |
| **Préproduction** | **OWASP ZAP** (DAST) + **Trivy** (images Docker) | Bloquant avant déploiement en production |
| **Dépendances tierces** | Vérification licence, maintenance active, historique CVE + génération **SBOM** | Validation Tech Lead / Security Champion |

---

## 3. Dispositif de veille technique, juridique et réglementaire (Compétence C8)

**Principe clé :** la veille est **filtrée par la cartographie applicative** (PHP/Symfony, React, PostgreSQL, Docker, WordPress) et débouche systématiquement sur une **action traçable**.

| Axe | Sources fiables | Fréquence | Responsable | Sortie & Action |
|---|---|---|---|---|
| **Vulnérabilités (Tech)** | **CERT-FR**, NVD/CVE, **CISA KEV**, GitHub Advisories, Dependabot | **Quotidienne** (alertes auto Slack/Jira) | DevSecOps + RSSI | Qualification (CVSS + EPSS + exposition) → ticket Jira selon SLA de C6 |
| **Opportunités tech** | OWASP, éditeurs frameworks, blogs sécu | **Mensuelle** | Security Champions | Évaluation nouveaux outils (ex. Passkeys/WebAuthn, SAST) → mise à jour **C7** |
| **Juridique & Réglementaire** | **CNIL** (RGPD / données de santé), **ANSSI** (**NIS2**, CSPN), EUR-Lex (**Cyber Resilience Act — CRA** : SBOM & signalement failles) | **Trimestrielle** | DPO + RSSI | Mise à jour **PSSI (C6)** et feuille de route conformité |

---

## 4. Analyse des compétences des équipes (Compétence C9)

Croisement de **l'enquête**, des **résultats d'audits** et d'**entretiens courts** (20 min avec les Leads et volontaires) :

| Groupe | Effectif | Profils | Constat enquête + audit | Niveau actuel → Cible |
|---|---|---|---|---|
| **G1 — Socle** | 5 | Devs juniors / PHP legacy | Ne maîtrisent pas OWASP Top 10 ni les bases *Security by Design* ; origine de la SQLi | **0–1 → 2** (Autonome) |
| **G2 — Pratique** | 5 | Devs confirmés (Symfony / React / Mobile) | Connaissent les bases mais failles IDOR et secrets en Git ; besoin de pratique sur la revue de code et l'API | **1–2 → 2+** |
| **G3 — Champions** | 2 | Lead Devs volontaires | Bon niveau technique, motivés pour devenir **Security Champions** ; besoin en *threat modeling* et animation | **2 → 3** (Référent) |
| **G4 — DevSecOps** | 2 | DevOps / Infra | À l'aise sur Docker/CI, mais pas de *security gates* ni de durcissement d'images (12 CVE Trivy) | **1–2 → 3** (DevSecOps) |
| **G5 — Pilotage** | 1 (+ direction) | Product Owner / Managers | Besoin de comprendre les risques, RGPD/CSPN et d'intégrer des *user stories* sécurité dans le backlog | **0–1 → 2** (Décideur) |

*Point critique détecté :* les 40 % qui se pensaient bons en SQLi alors que l'audit en a trouvé une prouvent l'intérêt d'ateliers **pratiques** plutôt que théoriques.

---

## 5. Plan de formation & Ateliers Security by Design (Compétence C10)

### 5.1 Programme des modules et ateliers (sur 1 trimestre)

| Module | Public | Format & Durée | Contenu concret |
|---|---|---|---|
| **M1 — Culture cyber & enjeux MedVault** | Tous (G1–G5) | Plénière interactive (1 h 30) | Retour sans blâme sur les audits, enjeux RGPD/CSPN, présentation PSSI (C6) |
| **M2 — Atelier *Attack & Fix* OWASP Top 10** | G1 + G2 | Lab pratique sur **OWASP Juice Shop** + code PHP/React (1 jour) | Exploiter puis corriger SQLi, XSS, **IDOR**, auth faible ; prise en main du référentiel C7 |
| **M3 — Atelier *Security by Design* & Threat Modeling** | G2 + G3 + G5 | Atelier collaboratif (demi-journée) | Appliquer **STRIDE** sur une vraie feature *MedVault Sign*, rédiger des *abuse cases* |
| **M4 — Revue de code sécurisée & Secrets** | G1 + G2 + G3 | *Secure Code Review* collective (3 h) | Relecture d'extraits anonymisés de l'entreprise, pratique de la check-list PR |
| **M5 — Pipeline DevSecOps & Durcissement Docker** | G4 + G3 | Atelier technique (1 jour) | Configurer **Trivy, Semgrep, OWASP ZAP, Gitleaks** en *security gates* CI/CD |
| **M6 — Parcours *Security Champions*** | G3 (+1 volontaire G2) | Coaching + 0,5 j/semaine dédié | Animer les revues sensibles, relayer la veille C8, préparer un **CTF interne** en clôture |

### 5.2 Pérennisation & Mesure d'efficacité (Modèle de Kirkpatrick)
- **Rituels continus :** *Lunch & Learn* sécurité de 30 min chaque mois (alimenté par la veille C8) + **module d'onboarding** obligatoire pour tout nouvel arrivant.
- **Évaluation sur 4 niveaux (Kirkpatrick) :**
  1. *Réaction* : questionnaire à chaud (> 4/5) et taux de participation (> 90 %) ;
  2. *Apprentissage* : quiz avant / après + validation des challenges pratiques (gain de score attendu > +40 %) ;
  3. *Comportement* : 100 % des PR avec check-list sécurité, baisse des secrets bloqués en pre-commit ;
  4. *Résultats* : **baisse de 70 % des vulnérabilités critiques/hautes** à l'audit à blanc CSPN (M+5) et respect des SLA de correction.

---

## 6. Adaptation au handicap selon le RGAA (Compétence C11)

En lien avec le **référent handicap / RH** et les besoins recensés dans l'enquête (1 collègue malvoyant, 1 collègue malentendante), toutes les formations appliquent les principes du **RGAA 4.1 (Perceptible, Utilisable, Compréhensible, Robuste)** :

- **Supports écrits (slides, référentiel C7, PDF) :**
  - Contrastes vérifiés (ratio ≥ 4,5:1), police sans-serif ≥ 14 pt, zoomable jusqu'à 200 % ;
  - **Aucune information codée uniquement par la couleur** (criticités accompagnées de libellés texte `[CRITIQUE]` et d'icônes) ;
  - **Textes alternatifs (`alt`)** sur tous les schémas STRIDE et d'architecture ;
  - PDF balisés + **version Markdown/HTML structurée (`H1–H3`)** compatible lecteurs d'écran (NVDA, VoiceOver) ; **jamais de code en capture d'écran**.
- **Sessions orales et vidéos (M1, replays, *Lunch & Learn*) :**
  - **Sous-titrage en direct** (visio Teams/Zoom) et **sous-titres synchronisés + transcription textuelle** sur tous les replays pour la collègue malentendante ;
  - Description orale systématique de tout ce qui est projeté à l'écran lors des démos pour le collègue malvoyant.
- **Ateliers pratiques et Quiz :**
  - Navigation **100 % au clavier** sur la plateforme de quiz, **sans chronomètre bloquant** (temps majoré prévu) ;
  - Labs accessibles en ligne de commande (`curl`, scripts, CLI) ou en **binômage (*pair programming*)** pour les interfaces graphiques complexes (ex. Burp Suite).
- **Évaluation continue :** ajout d'une question dédiée à l'accessibilité dans le questionnaire à chaud pour ajuster les sessions suivantes.
