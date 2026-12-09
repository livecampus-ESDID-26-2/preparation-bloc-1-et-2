# SOURCE 11 — Préparation orale : Questions probables du jury, Trame de soutenance et Check-lists C1–C11

---

# Questions probables du jury — BC01 & BC02

> **Rappel jury (RNCP37173) :** 1 responsable pédagogique + **2 professionnels externes** (au moins 3 ans d'expérience métier). Ils attendent des réponses **courtes, structurées, pragmatiques et argumentées**, comme un consultant face à un client.  
> À relire la veille de chaque épreuve.

---

## 1. Questions BC01 — Audit, Risques & CSPN

### C1 — Plan d'audit & cadre

**« Quelle est la différence entre un scan de vulnérabilités et un audit technique de sécurité ? »**
> Un scan (Nessus, Trivy) est un **outil automatisé** qui sort une liste brute de failles connues, avec des faux positifs. Un audit est une **démarche encadrée** qui qualifie l'exploitabilité réelle, évalue le contexte métier, teste la logique applicative et débouche sur un plan d'action priorisé.

**« Pourquoi le périmètre doit-il être signé par écrit avant de commencer ? »**
> Pour deux raisons : **juridique** (tester sans autorisation est une infraction pénale, atteinte à un STAD, art. 323-1 du Code pénal) et **opérationnelle** (éviter de casser un serveur de production ou de tester un hébergeur tiers non autorisé).

**« Boîte noire, grise ou blanche : laquelle choisir pour préparer une CSPN ? »**
> Une **combinaison**. En pré-audit interne, la **boîte grise + revue de code (boîte blanche)** est la plus efficace pour trouver un maximum de failles vite et corriger avant l'évaluation officielle. Le **CESTI**, lui, évaluera le produit en temps contraint (souvent boîte noire/grise avec la cible de sécurité).

**« Qu'est-ce qu'un prestataire PASSI ? »**
> Un *Prestataire d'Audit de la Sécurité des Systèmes d'Information* **qualifié par l'ANSSI**. Sa qualification garantit la compétence, la méthodologie et la déontologie sur 5 portées : architecture, configuration, code source, tests d'intrusion, organisationnel/physique.

### C2 — Analyse de risque & EBIOS RM

**« Pourquoi utiliser EBIOS RM plutôt qu'ISO/IEC 27005 ? »**
> ISO 27005 est un cadre générique qui dit *quoi* faire mais pas *comment*. **EBIOS RM** (ANSSI) est pleinement compatible avec ISO 27005, apporte **5 ateliers concrets**, prend en compte l'écosystème et les profils d'attaquants, et produit directement les biens sensibles et menaces attendus dans une **cible de sécurité CSPN**.

**« Quelle est la différence entre une valeur métier et un bien support ? »**
> La **valeur métier** est ce qui a de la valeur pour l'entreprise (ex. les dossiers patients, la chaîne de production). Le **bien support** est le composant technique qui la porte (ex. la base PostgreSQL, l'API, l'automate). On protège les biens supports pour préserver les valeurs métier.

**« Comment distinguez-vous un symptôme d'une cause racine ? »**
> Le symptôme, c'est la faille constatée (ex. une injection SQL sur `/login`). La cause racine, c'est ce qui a permis qu'elle arrive en production (ex. concaténation SQL, pas de revue de code, pas de SAST en CI, développeurs non formés). Corriger le symptôme répare aujourd'hui ; corriger la cause racine empêche que ça revienne.

**« Différence entre CVE, CVSS et EPSS ? »**
> **CVE** = identifiant unique d'une faille connue. **CVSS** = score de gravité technique (0–10). **EPSS** = probabilité qu'elle soit exploitée dans les 30 jours. Pour prioriser, je croise CVSS, EPSS (ou CISA KEV) et **l'exposition réelle** du composant.

### C3 & C4 — Rapport d'audit & Plan d'action

**« Comment présentez-vous le même audit à un DG et à un Lead Dev ? »**
> Avec **deux niveaux de lecture** dans le même rapport : une **synthèse managériale** (1–2 pages, risques métier/financiers/juridiques, points positifs, top 5 des priorités et budget) pour la direction, et des **fiches techniques détaillées** (preuves PoC, endpoints, correctifs précis) pour les développeurs et Ops.

**« Pourquoi mettre des points positifs dans un rapport d'audit ? »**
> Pour être objectif et favoriser l'adhésion des équipes. Un audit perçu comme un tribunal braque les développeurs et ralentit les corrections.

**« Vous avez 50 vulnérabilités. Vous corrigez quoi en premier ? »**
> Jamais par ordre alphabétique ni uniquement par score CVSS. Je priorise selon **Gravité × Vraisemblance × Exposition** : d'abord les **P1** (critiques/hautes exposées Internet ou exploitables sans authentification) et les *quick wins* (ex. activer MFA, révoquer un compte admin inutile), puis les mesures structurantes.

### C5 — Certification CSPN & ISO 27001

**« Quelle est la différence entre certification, qualification et accréditation ? »**
> - **Certification** : un tiers atteste qu'un **produit** (CSPN, Critères Communs) ou un **SMSI** (ISO 27001) respecte un référentiel.
> - **Qualification** : recommandation de l'**ANSSI** pour un produit ou un prestataire (PASSI, SecNumCloud).
> - **Accréditation** : reconnaissance de la compétence de **l'organisme évaluateur** lui-même (par le COFRAC).

**« La CSPN certifie-t-elle l'entreprise ? »**
> **Non.** La CSPN certifie **un produit précis** (une version d'application ou d'équipement, appelée TOE) évalué par un **CESTI agréé ANSSI** en temps et coût contraints (~25 jours-homme). Pour certifier l'organisation et sa gouvernance, c'est **ISO/IEC 27001**. Les deux sont complémentaires.

**« Qu'est-ce qu'une cible de sécurité (*Security Target*) ? »**
> C'est le document fondateur de la CSPN : il fige le produit évalué, son environnement, les biens sensibles, les menaces (issues d'EBIOS RM), les hypothèses et les fonctions de sécurité que le CESTI va vérifier.

---

## 2. Questions BC02 — Politique, Référentiel, Veille & Formation

### C6 — Politique de sécurité applicative

**« Comment éviter que votre PSSI reste un PDF mort dans un tiroir ? »**
> En la **co-construisant** avec les équipes (Devs, Ops, DPO, métiers), en la rendant **courte et proportionnée** à la criticité des applis, en la faisant **sponsoriser par la direction**, en la traduisant en règles concrètes dans le référentiel C7 et la CI/CD, et en la pilotant par des **KPI** et une revue annuelle (PDCA).

**« Que faites-vous si une équipe demande une dérogation à la politique pour livrer à temps ? »**
> Je ne dis pas « non » par dogmatisme : j'applique un **processus de dérogation formalisé** (durée limitée, ex. 30 jours max, mesure compensatoire temporaire comme une règle WAF, acceptation écrite du risque résiduel par la direction et ticket de correction planifié).

### C7 — Référentiel « Développeur Sécurité » & Security by Design

**« Que signifie concrètement *Security by Design* / *Shift Left* ? »**
> Intégrer la sécurité **dès les exigences et la conception** (OWASP ASVS, *threat modeling* STRIDE, choix d'un framework sûr comme Symfony/Doctrine/Twig) au lieu d'attendre le pentest avant la mise en production. Corriger en conception coûte 10 à 100 fois moins cher.

**« SAST vs DAST vs SCA : quelle différence et où les placez-vous ? »**
> - **SAST** (Bandit, Semgrep, SonarQube) lit le code source sans l'exécuter → sur chaque **Pull Request**.
> - **SCA** (Trivy, Dependabot, `composer audit`) vérifie les dépendances et images Docker → sur chaque **PR** et en continu.
> - **DAST** (OWASP ZAP, Burp) teste l'application qui tourne de l'extérieur → sur **préproduction** avant mise en prod.
> Les trois sont complémentaires et ne remplacent pas la revue de code humaine ni le pentest.

**« Pourquoi ne pas bloquer la CI dès le premier jour sur toutes les failles ? »**
> Si on bloque brutalement sur 500 vieilles alertes, les développeurs contournent l'outil. On démarre en **mode audit (warning)**, on nettoie les faux positifs, puis on active le **blocage uniquement sur les nouvelles failles Critiques/Hautes**.

### C8 — Veille technique et réglementaire

**« Comment évitez-vous d'être noyé sous les alertes CVE ? »**
> En **filtrant la veille sur la cartographie applicative et le SBOM** de l'entreprise, puis en priorisant par **CISA KEV / EPSS + exposition**. Une veille sans filtre ni ticket d'action ne sert à rien.

**« Quel texte européen récent impacte directement les éditeurs de logiciels ? »**
> Le **Cyber Resilience Act (CRA)** : il impose la sécurité par conception, la gestion des vulnérabilités sur tout le cycle de vie, le **SBOM** et le signalement des failles activement exploitées (dès septembre 2026, application complète fin 2027). À citer aux côtés du **RGPD** et de **NIS2**.

### C9 & C10 — Compétences & Plan de formation

**« L'enquête montre que les devs pensent maîtriser SQLi, mais l'audit en trouve. Comment réagissez-vous ? »**
> C'est le biais classique d'auto-évaluation. Je croise toujours le déclaratif avec les **constats d'audit** et je privilégie des **ateliers pratiques *Attack & Fix*** (OWASP Juice Shop, extraits anonymisés de l'entreprise) sans jamais blâmer les personnes.

**« Comment prouvez-vous à la direction que votre plan de formation est rentable ? »**
> Avec le **modèle de Kirkpatrick** sur 4 niveaux : satisfaction à chaud, progression aux quiz avant/après, changement de comportement (check-list PR, baisse des secrets bloqués en pre-commit) et **résultats mesurables** (baisse des vulnérabilités critiques/hautes à l'audit suivant et du délai de correction).

**« Quel est le rôle d'un *Security Champion* ? »**
> C'est un développeur volontaire au sein de chaque équipe qui sert de relais sécurité au quotidien (revues de code sensibles, *threat modeling*, veille). Pour que ça fonctionne, il doit avoir du **temps officiellement dédié** et une formation renforcée.

### C11 — Accessibilité & RGAA

**« En quoi le RGAA concerne-t-il une formation technique en cybersécurité ? »**
> Le **RGAA 4.1** (106 critères, basé sur WCAG : *Perceptible, Utilisable, Compréhensible, Robuste*) garantit que tout collaborateur en situation de handicap (visuel, auditif, moteur, cognitif) puisse suivre la formation dans les mêmes conditions : contrastes ≥ 4,5:1, **jamais d'info uniquement par la couleur**, textes alternatifs sur les schémas, sous-titres + transcriptions des vidéos, **code fourni en texte brut et jamais en image**, navigation clavier et temps majoré sur les quiz.

---

## 3. Questions transversales (lien BC01 ↔ BC02)

**« Quel est le lien entre le BC01 et le BC02 ? »**
> Le **BC01** diagnostique et corrige à un instant T (audit, analyse de risque EBIOS RM, plan d'action, préparation CSPN). Le **BC02** pérennise dans la durée (PSSI, référentiel développeur, veille, formation) pour que les mêmes vulnérabilités ne réapparaissent pas au sprint suivant.

**« Qu'avez-vous déjà mis en pratique dans vos propres projets ? »**
> Je peux m'appuyer sur mes réalisations concrètes :
> - **EBIOS RM** (ateliers 1 à 4 sur le cas industriel *MetalTech Solutions*) ;
> - **Audit & méthodologie** (fiches de préparation, analyse d'écarts ANSSI/ISO 27001, Nessus, Burp Suite, rapport de pentest SQLi Root-Me) ;
> - **DevSecOps** (pipeline CI GitHub Actions avec **Bandit** en SAST et **Trivy** en SCA sur conteneurs Docker) ;
> - **Développement sécurisé** (PHP MVC avec PDO requêtes préparées / entités immutables, et Symfony avec Doctrine / Twig / CSRF).

---

# Trame de soutenance orale — BC01 & BC02

> **Posture devant le jury (1 responsable pédagogique + 2 professionnels externes) :** tu es un **consultant / expert sécurité** qui présente ses conclusions à un **comité de direction (COMEX) + DSI/CTO**.  
> **Règle slides :** 1 message clé par slide, 3–5 points courts, des tableaux visuels, **zéro pavé de texte**.

---

## 1. Plan de soutenance BC01 — Audit, EBIOS RM & Préparation CSPN (10–12 slides)

| # | Titre de la slide | Contenu visuel | Compétence |
|---|---|---|---|
| **1** | Page de titre | Nom du client, produit cible (TOE), objectif CSPN, ton nom | Intro |
| **2** | Contexte & Cadrage | Enjeu métier + **nuance clé** : CSPN = produit (TOE) vs ISO 27001 = organisation | C1 / C5 |
| **3** | Plan d'audit & Cadre légal | Périmètre inclus/exclu, boîte grise/blanche, outils (Nessus/Burp/SAST/Trivy), planning, art. 323-1 & RGPD | **C1** |
| **4** | EBIOS RM — Enjeux & Socle (At. 1) | Tableau Valeurs Métier / Biens Supports / ER (Gravité 1–4) + scores socle ANSSI (0–3) | **C2** |
| **5** | EBIOS RM — Menaces & Scénarios (At. 2–4) | SR/OV retenus + schéma du scénario prioritaire (*Entrée → Chemin → Impact* / EE.1–EE.4) + Vraisemblance | **C2** |
| **6** | Synthèse d'audit & Points forts | Répartition des vulnérabilités par criticité + **2–3 points positifs** | **C3** |
| **7** | Zoom sur 2 vulnérabilités critiques | Fiche synthétique : PoC, impact DICT, **cause racine** (pas juste le symptôme) | **C2 / C3** |
| **8** | Analyse des écarts aux référentiels | Tableau de conformité (ANSSI, OWASP ASVS, ISO 27002, CSPN) | **C3** |
| **9** | Plan d'action priorisé (Atelier 5) | Matrice 2×2 (Tech/Org × Corr/Prév) + interactions SI + jalons P1→P4 + KPI + risque résiduel | **C4** |
| **10** | Feuille de route CSPN & Cible de sécurité | Ébauche Cible de sécurité (TOE, biens, menaces, fonctions) + frise chronologique jusqu'au CESTI | **C5** |
| **11** | Conclusion & Ouverture BC02 | Synthèse décisionnelle + ouverture : « corriger ne suffit pas, il faut ancrer par une politique & la formation » | Transversal |

---

## 2. Plan de soutenance BC02 — Politique, Référentiel, Veille & Formation (10–12 slides)

| # | Titre de la slide | Contenu visuel | Compétence |
|---|---|---|---|
| **1** | Page de titre | Entreprise, objectif « Sécuriser les développements & former au Security by Design », ton nom | Intro |
| **2** | Diagnostic des 3 données d'entrée | Synthèse visuelle : Cartographie (N1/N2/N3) + Failles d'audit + Résultats enquête (dont écarts déclaratif/réel) | C6 / C9 |
| **3** | Politique de Sécurité Applicative | Acteurs co-constructeurs, règles clés par criticité, SLA vulnérabilités, dérogations, PDCA / OWASP SAMM | **C6** |
| **4** | Référentiel « Développeur Sécurité » | Principes *Security by Design*, règles par stack réelle + 1 exemple visuel ❌/✅ | **C7** |
| **5** | Protocoles de tests & CI/CD | Frise S-SDLC : pre-commit (Gitleaks) → PR (check-list + SAST/SCA) → Préprod (DAST) → Prod | **C7** |
| **6** | Dispositif de veille (3 axes) | Tableau filtré par cartographie/SBOM : Technique (CERT-FR/KEV), Juridique (RGPD/NIS2/CRA), **Opportunités tech** | **C8** |
| **7** | Analyse des compétences | Matrice de compétences (0–3), biais déclaratif vs audit, **groupes de niveau G1→G5**, futurs *Security Champions* | **C9** |
| **8** | Plan de formation & Ateliers | Programme des modules (*Attack & Fix*, STRIDE, *Secure Code Review*, DevSecOps), planning trimestriel | **C10** |
| **9** | Pérennisation & Mesure (Kirkpatrick) | Réseau *Security Champions* (temps dédié), *Lunch & Learn*, onboarding + KPI sur les 4 niveaux Kirkpatrick | **C10** |
| **10** | Accessibilité & Handicap (RGAA 4.1) | 4 principes POUR appliqués concrètement aux supports, vidéos, quiz et labs + lien référent handicap | **C11** |
| **11** | Conclusion & Prochaines étapes | Synthèse ROI sécurité (baisse des vulnérabilités, culture *Shift Left*, conformité durable) | Transversal |

---

## 3. Phrases de transition pro (posture consultant)

- **Démarrage BC01 :** *« Avant de lancer le moindre outil, nous avons cadré le périmètre et levé une ambiguïté importante : la CSPN certifie le produit X, et non l'organisation entière. »*
- **Transition Audit → Plan d'action :** *« Corriger cette injection SQL répare le symptôme ; notre plan d'action traite aussi la cause racine pour qu'elle ne réapparaisse pas au prochain sprint. »*
- **Transition Enquête → Formation (BC02) :** *« L'enquête montre que 40 % des développeurs pensaient maîtriser les injections, alors que l'audit en a relevé une en production : nous avons donc choisi des ateliers pratiques Attack & Fix plutôt que des cours descendants. »*
- **Transition RGAA (BC02) :** *« L'accessibilité RGAA n'est pas une option réglementaire : en évitant le code en capture d'écran et en doublant les codes couleur par du texte, on rend la formation accessible aux personnes en situation de handicap et plus claire pour toute l'équipe. »*

---

# Check-lists anti-oubli avant rendu (BC01 & BC02)

> **Usage :** à passer systématiquement dans les **10 dernières minutes** avant de rendre le dossier ou avant la soutenance. Chaque ligne correspond à un point directement vérifié par un jury RNCP37173.

---

## Check-list BC01 — Auditer la sécurité des applications d'un SI (C1 → C5)

### C1 — Plan d'audit
- [ ] Contexte et objectifs clairs (dont objectif de préparation CSPN)
- [ ] **Périmètre INCLUS et EXCLUS** explicitement listés
- [ ] Approche justifiée (**boîte noire / grise / blanche**) + méthodes (code, config, pentest)
- [ ] **Moyens, ressources** (profils, jours-homme, outils : Nessus, Burp/ZAP, SAST, Trivy)
- [ ] **Organisation & planning** (étapes, jalons, plages horaires, réunion de lancement, *kill switch*)
- [ ] **Contraintes réglementaires** (autorisation écrite / Code pénal art. 323-1 STAD, RGPD/anonymisation, NDA)

### C2 — Analyse de sécurité & Analyse de risques
- [ ] **EBIOS RM** structuré : Valeurs Métier (VM) distinctes des Biens Supports (BS), Événements Redoutés (ER) + Gravité (1–4)
- [ ] **Socle de sécurité** évalué (mesures ANSSI 0–3 + preuves)
- [ ] **Sources de risque / Objectifs visés** (Motivation + Ressources 1–4)
- [ ] **Scénario stratégique** (Entrée → Chemin → Impact) **ET** **scénario opérationnel** (EE.1–EE.4 : Connaître/Rentrer/Trouver/Exploiter) + Vraisemblance (1–4)
- [ ] **Cohérence vérifiée :** chaque faille exploitée dans les scénarios est bien présente dans le socle / les constats
- [ ] **Causes racines** dégagées (pas seulement les symptômes techniques)

### C3 — Analyse des écarts & Rapport d'audit
- [ ] **Synthèse managériale** (1–2 pages, sans jargon, orientée risques métier + **points positifs** + top priorités)
- [ ] **Tableau d'écarts** par rapport aux référentiels (ANSSI, ISO 27001/27002, OWASP, CSPN) avec statuts (*Conforme / Partiel / Non conforme*)
- [ ] **Fiches de vulnérabilités** complètes : ID, OWASP/CWE, actif, cotation (CVSS/risque), preuve (PoC), impact DICT, cause racine, recommandation

### C4 — Plan d'action
- [ ] Couvre bien les **4 cases** : Technique Correctif · Technique Préventif · Organisationnel Correctif · Organisationnel Préventif
- [ ] Prend en compte les **interactions avec le SI** (BDD, annuaire/SSO, API/tiers, réseau, sauvegardes)
- [ ] Priorisation argumentée (P1/P2/P3/P4), avec **délai, responsable et KPI de validation** (contre-audit)
- [ ] **Risque résiduel** évoqué après traitement (Atelier 5 EBIOS RM)

### C5 — Préparation à la certification CSPN
- [ ] **Nuance clé posée :** CSPN = certification d'un **produit (TOE)** par un **CESTI** agréé ANSSI (vs **ISO 27001** = organisation/SMSI)
- [ ] Distinction maîtrisée : **Certification ≠ Qualification ≠ Accréditation**
- [ ] **Ébauche de Cible de Sécurité** présente (TOE, biens sensibles, menaces EBIOS, hypothèses, fonctions de sécurité)
- [ ] **Feuille de route réaliste** jusqu'au certificat (remédiation → documentation → audit à blanc PASSI → évaluation CESTI → maintien)

---

## Check-list BC02 — Mettre en place une politique de sécurisation (C6 → C11)

### Exploitation des données d'entrée
- [ ] Synthèse claire des **3 entrées** : enquête de niveau, cartographie applicative, résultats d'audits

### C6 — Politique de sécurité des applications
- [ ] Adaptée à la **criticité des applications** de la cartographie (N1/N2/N3) et aux enjeux métier
- [ ] **Acteurs associés** cités (Direction, RSSI, DSI/CTO, Devs/Ops, DPO, Métiers, RH)
- [ ] Règles concrètes : *Security by Design*, tests/Go-No-Go MEP, **SLA vulnérabilités**, séparation environnements, MFA, PCA/PRA, sous-traitants
- [ ] **Gouvernance** : processus de dérogation formalisé, KPI, revue annuelle (**PDCA** / OWASP SAMM)

### C7 — Référentiel « Développeur Sécurité »
- [ ] Principes **Security by Design** & **Privacy by Design** (RGPD art. 25) explicités
- [ ] Règles de codage ciblées sur les **vraies stacks de la cartographie** et les failles des audits
- [ ] **Frameworks / composants sécurisés** + critères de sélection (maintenance, CVE, **SBOM**)
- [ ] **Protocoles concrets** : check-list Pull Request + pipeline CI/CD (**SAST, SCA, DAST** + *security gates* progressives)
- [ ] Format vivant et adoptable (wiki/Git, exemples ❌/✅)

### C8 — Veille technique, juridique et réglementaire
- [ ] **3 axes couverts** : Technique (CERT-FR, CVE/NVD, CISA KEV, EPSS) · Juridique/Réglementaire (RGPD, NIS2, **CRA**, LPM) · **Opportunités technologiques**
- [ ] Filtrage par la **cartographie / SBOM**
- [ ] Organisation concrète : sources, fréquence, responsable, **action traçable** (ticket, MAJ C6/C7)

### C9 — Analyse des compétences des équipes
- [ ] **Matrice de compétences** construite à partir de l'enquête (échelle 0–3)
- [ ] **Croisement déclaratif vs résultats d'audits** (repérer les biais d'auto-évaluation)
- [ ] Proposition d'**entretiens ciblés** (freins, volontaires *Security Champions*, besoins d'aménagements)
- [ ] **Groupes de niveau / métiers** clairement définis avec niveau actuel → cible

### C10 — Plan de formation & Sensibilisation
- [ ] Parcours **différenciés par public** (juniors, confirmés, leads, Ops, managers/PO — reco ANSSI)
- [ ] **Ateliers pratiques** (*Attack & Fix* sur Juice Shop / code maison, *Security by Design* / **STRIDE**, *Secure Code Review*)
- [ ] **Pérennisation** : réseau de **Security Champions** (avec temps dédié), *Lunch & Learn*, onboarding
- [ ] **Mesure d'efficacité** sur les **4 niveaux de Kirkpatrick** (Réaction, Apprentissage, Comportement, Résultats)

### C11 — Accessibilité & Handicap (RGAA)
- [ ] **RGAA 4.1** et principes **POUR** (Perceptible, Utilisable, Compréhensible, Robuste) cités
- [ ] Mesures concrètes par support : contrastes ≥ 4,5:1, **jamais uniquement la couleur**, `alt` sur schémas, PDF balisés, **jamais de code en image**, sous-titres + transcriptions, navigation clavier, temps majoré, binômage labs
- [ ] Coordination avec le **référent handicap / RH** en amont et évaluation dans le questionnaire à chaud
