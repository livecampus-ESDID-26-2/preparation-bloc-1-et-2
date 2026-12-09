# Prompts IA prêts à l'emploi — Jour J (BC01 & BC02)

> **Règle d'or :** ne demande jamais à l'IA *« fais mon examen »* d'un seul bloc (elle reste vague et oublie des compétences). Découpe en **4 étapes** : **1. Initialisation** → **2. Extraction du sujet** → **3. Production guidée par template** → **4. Crash-test Jury**.

---

## Étape 1 — Initialiser l'IA (obligatoire au début de la session)

```text
Tu es mon assistant senior en cybersécurité applicative. Je passe une épreuve du titre RNCP37173 « Expert en sécurité des développements informatiques » (Niveau 7).

Lis attentivement le fichier CONTEXTE-IA.md ci-dessous (compétences officielles, pièges à éviter, posture consultant).
Confirme-moi simplement que tu as compris les règles, puis attends que je te donne l'énoncé du sujet.

[COLLER LE CONTENU DE CONTEXTE-IA.md]
```

---

## Étape 2 — Analyser le sujet brut sans rien rater

```text
Voici l'énoncé complet de mon épreuve [BC01 / BC02].
Avant de rédiger quoi que ce soit :
1. Extrais toutes les données factuelles clés (entreprise, applications/stack, contraintes, résultats d'audits, enquête, délais, exigences).
2. Liste les pièges ou subtilités cachés dans l'énoncé (ex. CSPN = produit vs ISO 27001, contradictions entre enquête et audits, handicap signalé, systèmes legacy).
3. Fais le mapping entre les éléments du sujet et chacune des compétences [C1 à C5 / C6 à C11].
4. Signale ce qui manque dans l'énoncé et propose des hypothèses réalistes marquées [Hypothèse].

Ne rédige pas encore le livrable final.

[COLLER L'ÉNONCÉ]
```

---

## Étape 3A — Produire le livrable BC01 (avec ton template)

```text
À partir de ton analyse du sujet, remplis le template BC01 ci-dessous de manière complète, concrète et exploitable devant un jury professionnel externe.

Exigences strictes :
- Zéro généralité creuse : chaque ligne doit citer des éléments réels du sujet.
- Cohérence EBIOS RM : chaque étape de l'Atelier 3 et de l'Atelier 4 (Connaître/Rentrer/Trouver/Exploiter) DOIT correspondre à une faille du socle (Atelier 1b).
- Chaque vulnérabilité de C3 doit préciser : OWASP/CWE, preuve, impact DICT, CAUSE RACINE et recommandation.
- Le plan d'action C4 doit couvrir les 4 cases (Technique/Organisationnel × Correctif/Préventif) ET les interactions avec le SI, avec priorité, délai, responsable et KPI.
- C5 doit inclure une ébauche de Cible de Sécurité CSPN (TOE, biens sensibles, menaces, hypothèses, fonctions de sécurité) + feuille de route CESTI.

[COLLER template-bc01-audit-ebios-cspn.md]
```

---

## Étape 3B — Produire le livrable BC02 (avec ton template)

```text
À partir de ton analyse du sujet (enquête, cartographie applicative, résultats d'audits), remplis le template BC02 ci-dessous.

Exigences strictes :
- C6 : politique proportionnée à la criticité des applis de la cartographie, avec acteurs, SLA vulnérabilités, dérogations et PDCA.
- C7 : règles de codage concrètes adaptées aux VRAIES technos de la cartographie (avec 2–3 exemples « Mauvais code / Bon code »), check-list PR et protocoles SAST/SCA/DAST en CI.
- C8 : veille filtrée par la cartographie/SBOM couvrant les 3 axes (technique, juridique RGPD/NIS2/CRA, ET opportunités technologiques).
- C9 : matrice de compétences exploitant l'enquête ET croisant avec les écarts réels des audits.
- C10 : plan de formation différencié par groupes, ateliers pratiques Security by Design / Attack & Fix, Security Champions et évaluation Kirkpatrick (4 niveaux).
- C11 : adaptations concrètes RGAA 4.1 (POUR) sur supports, vidéos, quiz et labs.

[COLLER template-bc02-politique-formation.md]
```

---

## Étape 4 — Prompt « Crash-test Jury » (le plus rentable avant de rendre !)

```text
Change de casquette : tu es maintenant un JURY RNCP37173 composé de 2 professionnels externes exigeants (RSSI + Architecte Sécurité) et 1 responsable pédagogique.

Relis mon livrable ci-dessous et évalue-le SANS COMPLAISANCE :
1. Vérifie compétence par compétence ([C1 à C5 / C6 à C11]) si elle est : Validée / Partielle / Absente.
2. Pointez toute incohérence interne (ex. faille citée en audit absente du plan d'action, scénario EBIOS non justifié par le socle, techno inventée absente du sujet).
3. Liste les 5 points les plus faibles à corriger en priorité en 10 minutes.
4. Pose-moi les 5 questions pièges que tu me poserais en soutenance sur CE dossier précis, avec la réponse idéale courte pour chacune.

[COLLER MON LIVRABLE]
```

---

## Bonus — Prompt pour générer des slides de soutenance (si oral)

```text
Transforme mon livrable validé ci-dessous en un plan de soutenance de 10 à 12 slides (durée cible : [15 / 20] minutes).
Pour chaque slide, donne :
- Un titre orienté décision / message clé (pas juste « Analyse de risques ») ;
- 3 à 5 bullet points ultra-courts (max 10 mots par ligne, zéro pavé) ;
- Le visuel ou tableau à afficher ;
- Ce que je dois dire à l'oral (3 phrases clés, posture consultant).
```
