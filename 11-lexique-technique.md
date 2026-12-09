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
