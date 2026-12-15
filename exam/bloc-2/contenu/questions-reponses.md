# Questions / réponses — BC02 SecureDev (slide par slide)

> Candidat : **MASIA Antoine** · Support : `output/MASIA-Antoine-soutenance-bloc-2.pptx`  
> Pour chaque terme : **ce que c'est**, **pourquoi sur la slide**, **phrase à dire**.

---

## Slide 2 — Diagnostic

### Pourquoi partir des 3 annexes ?

Parce que le sujet impose enquête + cartographie + audit. Une politique générique hors contexte ne couvre pas SecureDev.

> « Je construis la formation sur les preuves du sujet, pas sur un catalogue théorique. »

### Que retenir des effectifs 15 / 25 / 10 ?

50 collaborateurs. Majorité **intermédiaire**. Lacune commune : **automatisation des tests** et pratiques avancées. Les reco « À définir » du PDF, c’est mon plan d’ateliers.

### Apps A / B / C ?

- **A** portail utilisateurs → MFA + validation entrées  
- **B** API données clients → SQLi + contrôle d’accès  
- **C** outil projets interne → absence de tests auto  

Flux A↔B et C↔B : l’API B est le cœur des données.

---

## Slide 3 — Flux entre les applications

### Pourquoi l'API B est le point central ?

Les deux flux de l'annexe 3 passent par elle : A ↔ B (données clients) et C ↔ B (données de projet). En plus, elle est exposée aux clients externes. Une faille sur B (SQLi, contrôle d'accès) expose donc les données de toutes les applications.

> « Sécuriser l'API B en premier, c'est protéger les trois applications d'un coup. »

### Pourquoi les failles sont écrites « Faille audit » et pas seulement en rouge ?

Pour ne pas transmettre l'information uniquement par la couleur : c'est une règle RGAA, la même que je demande pour les supports de formation (slide 34).

---

## Slide 4 — Politique (C6)

### C'est quoi une politique de sécurité applicative ?

Les règles officielles qui disent **comment** SecureDev développe et exploite ses apps de façon sécurisée (qui décide, quoi obligatoire, quels délais, quelles exceptions).

### Qui fait quoi parmi les acteurs ?

- **Direction** : valide la politique, donne le budget et le temps de formation.
- **RSSI** : écrit et fait appliquer la politique, signe les exceptions, suit les indicateurs.
- **CTO** : choisit les outils et fait intégrer les contrôles dans le pipeline.
- **Lead Devs** : appliquent le référentiel dans leur équipe, font les revues de code, décident du Go / No-Go avec les Champions.
- **PO** : ajoute les exigences de sécurité dans les user stories et priorise les corrections dans le backlog.
- **RH** : organisent les formations et l'onboarding, avec le référent handicap.

### Pourquoi des délais de correction 2 jours / 1 semaine / 1 mois / 3 mois ?

Pour rendre la remédiation **mesurable**. Critique (SQLi) = 48 h ; Élevée (MFA) = 7 j ; Moyenne (droits) = 30 j ; Faible = 3 mois. Ce sont les 4 niveaux de criticité de l'audit.

### C'est quoi une exception, et la revue annuelle ?

- **Exception** (dérogation) : une faille qu'on ne peut pas corriger dans le délai. Elle dure **1 mois maximum**, elle est signée par le RSSI et accompagnée d'une **protection temporaire** (ex. un WAF qui bloque l'attaque en attendant le correctif).
- **Revue annuelle** : on relit et on améliore la politique chaque année. Les termes techniques derrière :

- **PDCA** : améliorer la politique chaque année.  
- **OWASP SAMM** : mesurer la maturité sécu logicielle et prioriser les progrès.

---

## Slide 5 — Référentiel (C7)

### C'est quoi le référentiel « développeur sécurité » ?

Le **mode d’emploi technique** des règles C6 : comment coder (SQL, auth, secrets, erreurs) de façon vérifiable en revue de code / CI.

### Security by Design ?

Intégrer la sécurité **dès la conception** (menaces, contrôles), pas après la MEP.

### Pourquoi contrôles côté serveur ?

Le front peut être contourné. Un IDOR se corrige en vérifiant les droits **sur le serveur** pour chaque ressource.

---

## Slides 6 à 11 — Les 6 règles en détail

### Pourquoi une slide par règle ?

Le sujet demande les « principaux protocoles de développement du référentiel ». Chaque slide montre la règle concrète (Interdit / Obligatoire), la faille SecureDev qu'elle corrige et l'outil qui la vérifie.

### Requête préparée, c'est quoi exactement ?

La requête est envoyée d'abord, avec un trou (`WHERE id = ?`), puis la donnée séparément. La base traite la donnée comme une valeur, jamais comme du code : la SQLi devient impossible.

### IDOR ?

*Insecure Direct Object Reference* : changer `/clients/123` en `/clients/124` et voir les données d'un autre client parce que le serveur ne vérifie pas le propriétaire.

### Pourquoi Argon2id ou bcrypt et pas SHA-256 ?

Ce sont des hachages **lents** et **salés** : un attaquant qui vole la base met des années à retrouver les mots de passe. SHA-256 est trop rapide.

### Pourquoi une slide Secrets alors que l'audit n'en parle pas ?

C'est une règle **préventive** : sans tests automatisés (faille 4 de l'audit), une fuite de secret ne serait pas détectée. Je le dis honnêtement au jury.

### Pourquoi interdire d'envoyer des secrets ou des données à une IA ?

Ce qu'on envoie à un assistant IA (ChatGPT, Copilot, agent de code) part sur les **serveurs d'un fournisseur externe** : il peut être conservé, journalisé, voire servir à entraîner le modèle. Pour des données clients, c'est un transfert de données personnelles à un tiers, encadré par le **RGPD**.

### Et le code généré par une IA ?

Il passe **la même revue humaine et les mêmes analyses** (SAST, SCA) que le reste : il peut contenir une injection SQL ou un contrôle d'accès oublié. Les bibliothèques qu'une IA propose sont vérifiées avant l'ajout, à cause du **slopsquatting** : l'IA invente parfois un nom de paquet qui n'existe pas, et des attaquants publient ensuite un paquet piégé sous ce nom.

### Comment l'appliquer concrètement ?

- Exclure les fichiers sensibles (.env, clés) de l'IA : `.cursorignore`, exclusions de contenu Copilot. Un agent de code lit seul les fichiers du projet.
- Utiliser des **données fictives ou anonymisées** dans les prompts.
- N'utiliser que les **outils IA validés** par SecureDev (offre entreprise, sans entraînement sur nos données).
- Un secret envoyé par erreur à une IA = une fuite : **révocation et rotation** immédiates.

### Échec sécurisé ?

En cas d'erreur (base injoignable, exception), l'application **refuse** l'accès au lieu de le laisser ouvert.

### SBOM ?

*Software Bill of Materials* : la liste de tous les composants d'une application. Quand une CVE sort, on sait tout de suite si SecureDev est touché.

---

## Slide 12 — Remédiation

### Ordre de priorité ?

1. **SQLi API** (Critique)  
2. **MFA admin** (Élevée)  
3. Droits trop larges  
4. Industrialiser les tests auto  

### Lien faille → formation ?

Chaque correctif devient un atelier : anti-SQLi, MFA/auth, RBAC, pipeline SAST/DAST.

> « Corriger sans former fait revenir la faille au prochain sprint. »

---

## Slide 13 — Automatisation

### SAST / SCA / DAST ?

| Sigle | Quand | Quoi |
|---|---|---|
| **SAST** | Sur le code (PR) | Bugs/patterns dangereux |
| **SCA** | Sur les dépendances | CVE connues des libs |
| **DAST** | Sur l’app qui tourne | Attaques simulées (ZAP) |

### Pourquoi SonarQube ici ?

Cité dans l’enquête (niveau intermédiaire) : point d’appui déjà connu, à brancher en gate PR.

### Go/No-Go MEP ?

Pas de mise en production si une faille **Critique/Haute** reste ouverte sans dérogation RSSI.

---

## Slides 14 à 19 — Les 6 étapes du pipeline

### Pourquoi 6 étapes et pas un seul scan ?

Le sujet demande des outils « à chaque étape d'un projet ». Chaque étape attrape un type de problème différent : un secret au commit, une SQLi dans le code en PR, une bibliothèque vulnérable au build, une faille exploitable en préprod, une attaque en production.

### Pre-commit : et si le développeur le contourne ?

C'est possible (`--no-verify`). C'est pour ça que la CI relance les mêmes contrôles à l'étape Pull Request : le poste du développeur n'est qu'un premier filet.

### SAST, SCA, DAST : la différence en une phrase ?

**SAST** lit notre code · **SCA** vérifie les bibliothèques des autres · **DAST** attaque l'application qui tourne.

### Pourquoi scanner l'image au build ?

Notre code peut être propre et l'image contenir une vieille bibliothèque système vulnérable. Hypothèse à dire au jury : les apps sont en conteneurs, le sujet ne le précise pas.

### Go / No-Go : qui décide ?

Le pipeline, automatiquement : aucune faille Critique ou Haute ouverte. Le Tech Lead et le Security Champion valident ; le RSSI n'intervient que pour signer une exception.

### Que surveille-t-on en production ?

Les logs de sécurité de l'API B (connexions échouées, refus d'accès, rafales de requêtes), les droits des comptes, et les nouvelles CVE remontées par la veille.

---

## Slide 20 — Veille (C8)

### Pourquoi filtrer par A/B/C ?

Sinon la veille noie l’équipe. On ne traite que ce qui touche la stack / les apps SecureDev.

### CERT-FR / CISA KEV ?

- **CERT-FR** : alertes FR de référence.  
- **CISA KEV** : vulnérabilités **activement exploitées** → priorité haute.

### Lien avec la politique ?

Alerte qualifiée (CVSS + exposition) → **ticket** avec le délai de correction de la politique (slide 4).

---

## Slides 21 à 25 — La veille en détail

### CVE, NVD, CISA KEV : la différence ?

- **CVE** : l'identifiant unique d'une faille publique (ex. CVE-2021-44228).
- **NVD** : la base américaine qui donne un score CVSS à chaque CVE.
- **CISA KEV** : la liste des failles **déjà exploitées** par des attaquants → priorité absolue.

### NIS2 s'applique-t-il à SecureDev ?

Ça dépend de sa taille et de son secteur, que le sujet ne précise pas. Même hors champ, ses clients peuvent exiger les mêmes mesures par contrat. Je le dis avec prudence.

### C'est quoi le CRA ?

Le *Cyber Resilience Act* : règlement européen qui impose la sécurité des produits numériques vendus dans l'UE (mises à jour, SBOM, signalement des failles exploitées). Signalement obligatoire depuis septembre 2026, exigences complètes fin 2027.

### Pourquoi une veille « opportunités » ?

Le libellé de C8 le demande explicitement. Exemple : les passkeys remplacent le mot de passe par une authentification forte, ce qui aide sur la faille MFA.

### Comment éviter d'être noyé sous les alertes ?

En comparant chaque alerte au SBOM : on ne garde que les composants réellement utilisés par A, B et C, puis on priorise (CVSS, KEV, exposition).

---

## Slide 26 — Compétences (C9)

### Pourquoi 3 parcours ?

Reco de différencier les publics. 15 / 25 / 10 n’ont pas les mêmes besoins.

### Pourquoi des entretiens en plus du questionnaire ?

Le questionnaire est **déclaratif** : chacun s'évalue lui-même. Les entretiens, le croisement avec l'audit et un test pratique d'entrée donnent le **niveau réel**. C'est aussi le libellé officiel de C9 : « questionnaires **et** entretiens ».

### C'est quoi un Security Champion ?

Un dev **avancé** (parmi les 10) avec **temps dédié** pour animer la sécu dans son équipe, relayer le référentiel et aider en revue.

---

## Slides 27 à 30 — Compétences en détail

### C'est quoi un lab ?

Un environnement d'entraînement **volontairement vulnérable** (ex. OWASP Juice Shop) : on y attaque et corrige des failles sans aucun risque pour la production.

### Que se passe-t-il si le test pratique contredit le questionnaire ?

Le développeur change de groupe. On forme sur le niveau **réel**, pas sur le niveau déclaré.

### Pourquoi les intermédiaires sont-ils prioritaires ?

Ils sont 25 sur 50, et leur lacune (pas de tests de sécurité automatisés) correspond à la faille 4 de l'audit. Les former a le plus d'impact.

### C'est quoi STRIDE ?

Une méthode pour lister les menaces d'une application : usurpation d'identité, modification de données, répudiation, fuite d'information, déni de service, élévation de privilèges.

### Comment mesurer que la formation des débutants a marché ?

Quiz réussi (Kirkpatrick niveau 2) puis capacité à corriger seul une SQLi avec une requête préparée, et plus de SQLi détectées dans leurs pull requests (niveau 3).

---

## Slide 31 — Planning des ateliers (C10)

### Attack & Fix ?

Atelier pratique : reproduire une faille (ex. SQLi) puis appliquer le correctif du référentiel.

### Pourquoi ce calendrier ?

Mois 1 : le socle et la faille Critique (SQLi). Mois 2 : MFA et contrôle d'accès. Mois 2–3 : automatisation. Mois 3 : former les Champions qui prendront le relais.

---

## Slides 32 et 33 — Organisation et mesure de la formation

### C'est quoi un Lunch & Learn ?

Une session courte (1 h) chaque mois, à l'heure du déjeuner : un Security Champion présente un sujet, par exemple une nouvelle faille repérée par la veille ou un nouvel outil. Ça entretient les acquis, qu'on oublie vite sans rappel.

### C'est quoi l'onboarding ?

L'intégration des nouveaux arrivants. Chaque nouveau développeur suit le socle sécurité dès son arrivée, avant de coder ; sinon il risque de réintroduire les failles déjà corrigées.

### Pourquoi 12 personnes maximum et 3 h ?

À 12, chacun pratique sur son poste et le formateur peut aider tout le monde. 3 h laissent le temps de reproduire une faille puis de la corriger.

### C'est quoi le modèle de Kirkpatrick ?

Le modèle classique pour évaluer une formation, en 4 niveaux :

1. **Satisfaction** : questionnaire en fin d'atelier (utile, clair, adapté ?).
2. **Apprentissage** : quiz avant et après l'atelier.
3. **Comportement** : dans les mois suivants, le code respecte le référentiel dans les pull requests.
4. **Résultats** : moins de failles trouvées par le pipeline, en production et au prochain audit.

### Pourquoi ne pas s'arrêter à la satisfaction ?

Un atelier peut plaire sans rien changer. Ce qui compte pour SecureDev, c'est le niveau 4 : par exemple, aucune injection SQL au prochain test d'intrusion de l'API B.

---

## Slides 34 et 35 — Accessibilité (C11)

### C'est quoi le RGAA ?

Le **Référentiel Général d'Amélioration de l'Accessibilité**, publié par l'État. Il dit comment rendre un contenu numérique utilisable par les personnes handicapées. Il reprend la norme internationale **WCAG 2.1** au niveau **AA**, le niveau visé en France (les niveaux vont de A à AAA).

### Que veut dire POUR ?

- **Perceptible** : on peut voir ou entendre le contenu (description des schémas, sous-titres).
- **Utilisable** : on peut tout faire, même sans souris (lab au clavier).
- **Compréhensible** : le contenu est clair et toujours organisé de la même façon.
- **Robuste** : il fonctionne avec les outils d'aide comme le lecteur d'écran.

### C'est quoi un contraste de 4,5:1 ?

L'écart de luminosité minimum entre le texte et le fond. Noir sur blanc = 21:1 (le maximum). Du gris clair sur blanc est en dessous : illisible pour un malvoyant.

### C'est quoi le texte alternatif (alt) et un PDF balisé ?

- **Alt** : une courte description cachée derrière une image, que le lecteur d'écran lit à voix haute.
- **PDF balisé** : le PDF contient la structure (titres, listes, tableaux). Sans balises, le lecteur d'écran lit le texte dans le désordre.

### Pourquoi sous-titres, clavier, binômage et temps majoré ?

Chaque mesure répond à un handicap précis :

- **sous-titres + transcription** : personnes sourdes ou malentendantes ;
- **navigation clavier** : handicap moteur, quand on ne peut pas utiliser de souris ;
- **binômage** : troubles dys ou de l'attention, pour être aidé pendant l'atelier ;
- **temps majoré** : ne pas être pénalisé par la vitesse au quiz et au lab.

### L'enquête ne parle pas de handicap, pourquoi le prévoir ?

Un handicap n'est pas toujours visible ni déclaré. Et ces mesures servent à tous : sous-titres dans un open space, bon contraste sur un vidéoprojecteur.

> « L'accessibilité des supports n'est pas optionnelle : C11 est évalué, et ça aide toute l'équipe. »

---

## Slide 36 — Coût de la formation vs coût d'une faille

### D'où viennent tes chiffres ?

Ce sont des **ordres de grandeur avec des hypothèses annoncées** : développeur à 50 €/h chargé, formateur à 1 500 €/jour, 14 ateliers de 3 h. Le chiffre d'affaires de SecureDev n'est pas donné, donc je n'ai pas calculé l'amende en pourcentage.

### Comment calcules-tu le coût par personne ?

Son temps de formation × 50 €/h, plus sa part des coûts communs (formateur + supports = 19 500 € / 50 = 390 €). Débutant : 7 h → 740 €. Intermédiaire ou avancé : 10 h → 890 €. Moyenne : 845 €.

### L'amende RGPD peut-elle vraiment monter à 10 M€ ?

Oui en théorie : pour un défaut de sécurité, le plafond est de 10 M€ ou 2 % du chiffre d'affaires mondial, le montant le plus élevé (4 % / 20 M€ pour les manquements les plus graves). En pratique, la CNIL proportionne l'amende à la taille de l'entreprise : j'ai pris 100 000 € pour une PME.

### Quel est le coût le plus lourd dans une fuite ?

La perte de confiance : clients qui partent, contrats perdus ou pénalités. L'amende n'est qu'une partie du coût.

### Tu n'as pas compté le temps des Security Champions ?

Non : c'est un coût récurrent (~10 % de leur temps), qui remplace en partie le recours à un consultant externe. Et une partie de la formation peut être financée par l'OPCO selon la taille de l'entreprise.

---

## Slide 37 — Conclusion

### Message clé ?

- **Tout de suite** : corriger les injections SQL de l'API B et activer le MFA des administrateurs.
- **Sous 90 jours** : publier le référentiel, ajouter les tests bloquants dans le pipeline, faire le 1er cycle d'ateliers.
- **Sous 6 mois** : un Security Champion actif par équipe, et la maturité mesurée avec OWASP SAMM.

La formation fait vivre la politique : sans elle, les mêmes failles reviennent au prochain audit.

### Comment savoir si ça marche ?

Avec des indicateurs simples :

- **moins de failles critiques et élevées** trouvées par le pipeline et les audits ;
- **délais de correction respectés** : le temps entre la découverte d'une faille et sa correction (objectifs : critique 2 jours, élevée 1 semaine, moyenne 1 mois, faible 3 mois) ;
- **90 % des pull requests relues avec la checklist sécurité** (entrées validées, droits vérifiés, pas de secret dans le code) ;
- **satisfaction des ateliers ≥ 4/5**.

### C'est quoi OWASP SAMM ?

Le *Software Assurance Maturity Model* : une grille qui note de 0 à 3 la maturité sécurité du développement (gouvernance, conception, code, tests, exploitation). On la mesure au début puis à 6 mois pour prouver le progrès.

### C'est quoi une « gate » ?

Un test bloquant dans le pipeline : si un outil trouve une faille critique, le code ne part pas en production.

---

## Pièges jury fréquents BC02

| Piège | Réponse courte |
|---|---|
| « Pourquoi former si on patch ? » | Sans formation, la même erreur revient au sprint suivant. |
| « Une seule formation pour tous ? » | Non : 15/25/10 → parcours différenciés. |
| « La veille suffit ? » | Non : une alerte sans ticket ni délai de correction = information morte. |
| « C11 hors sujet ? » | Compétence RNCP explicite BC02 ; supports de formation accessibles. |
| « Quels outils exactement ? » | Gitleaks, SonarQube/Semgrep, audit deps, ZAP, Trivy — gates bloquantes. |
