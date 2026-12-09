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
