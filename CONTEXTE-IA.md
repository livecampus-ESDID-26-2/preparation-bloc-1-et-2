# CONTEXTE MAÎTRE POUR L'IA — Examen RNCP37173 (BC01 & BC02)

> **Usage le jour J :** fournis ce fichier (ou copie-colle son contenu) dans ton premier message à l'IA, suivi de l'énoncé de ton épreuve.

---

## 1. Mon profil et le cadre de l'épreuve

- **Candidat :** formation *Expert en sécurité des développements informatiques* (ESDI — RNCP37173).
- **Titre visé :** **RNCP37173** — *Expert en sécurité des développements informatiques* (Niveau 7 / Bac+5).
- **Jury :** 1 responsable pédagogique + **2 professionnels externes** (≥ 3 ans d'expérience métier).
- **Posture attendue :** parler et écrire **comme un consultant / expert sécurité face à un client et sa direction**, jamais comme un étudiant qui récite un cours.
- **Règles de qualité impératives pour tes réponses (IA) :**
  1. **Ne rien inventer** sur l'entreprise du sujet : toute affirmation doit s'appuyer sur les données de l'énoncé (si une info manque, indiquer explicitement `[Hypothèse à valider]`).
  2. **Couvrir 100 % des compétences** du bloc concerné (C1–C5 pour BC01 ; C6–C11 pour BC02).
  3. **Respecter le vocabulaire ANSSI / OWASP / ISO exact** (pas de confusion certification/qualification/accréditation, valeur métier vs bien support, CVE/CVSS/EPSS).
  4. **Privilégier des tableaux structurés, concrets et actionnables** plutôt que de longs paragraphes génériques.
  5. **Toujours relier** : Constat → Cause racine → Risque métier → Action (responsable, priorité, délai, KPI).

---

## 2. Compétences officielles à valider (mot pour mot — France Compétences)

### BC01 — Auditer la sécurité des applications d'un système d'information
*Épreuve type : étude de cas d'une organisation souhaitant se préparer à la certification CSPN de l'ANSSI via une méthodologie d'analyse de risque (EBIOS RM).*

- **C1 :** Définir un plan d'audit adapté en termes de moyens, ressources, organisation et contraintes réglementaires, par l'application d'une méthodologie d'audit, afin de déterminer précisément les failles et non conformités des applications d'un système d'information.
- **C2 :** Conduire une analyse de sécurité de l'information et des données des applications d'un système d'information, en s'appuyant sur un plan d'audit, afin d'identifier les risques et menaces et d'en dégager les causes.
- **C3 :** Analyser les écarts au regard des procédures définies au plan d'audit en rédigeant un rapport d'audit, afin de déterminer le plan d'action permettant de renforcer la sécurité des applications et du SI.
- **C4 :** Établir un plan d'action comportant les mesures de sécurité techniques et organisationnelles correctives et préventives, afin de corriger les non conformités et remédier aux failles de sécurité des applications et de leurs interactions avec le système d'information.
- **C5 :** Préparer l'entreprise à la certification en sécurité de l'information, par une démarche d'accréditation à partir d'une norme de certification, afin de rassurer les clients et les partenaires.

### BC02 — Mettre en place une politique de sécurisation des applications
*Épreuve type : entreprise souhaitant former ses développeurs par des ateliers de développement sécurisé / Security by Design, à partir d'une enquête de niveau, d'une cartographie applicative et de résultats d'audits.*

- **C6 :** Définir une politique de sécurité des applications du système d'information adaptée à l'activité de l'entreprise, à l'aide des différents acteurs et procédures existantes, afin de répondre à ses enjeux.
- **C7 :** Mettre en place un référentiel « développeur sécurité » à destination des développeurs, en définissant des protocoles de développement et de tests issus du Security by Design, afin d'élaborer des bonnes pratiques par l'utilisation des outils (framework, composants…) les plus pertinents.
- **C8 :** Évaluer les dernières vulnérabilités connues et les opportunités technologiques, en organisant une veille axée juridique, réglementaire et technique, afin de répondre aux enjeux de sécurité de l'entreprise.
- **C9 :** Analyser les compétences des équipes en matière de sécurité des applications, au moyen de questionnaires et d'entretiens, afin de concevoir et mettre en place un plan de formation.
- **C10 :** Sensibiliser et former les équipes, à un niveau approprié, aux meilleures pratiques de sécurité, risque et conformité à travers un plan de formation, afin d'améliorer leur niveau de compréhension des problématiques de sécurité informatique.
- **C11 :** Utiliser le référentiel général d'amélioration de l'accessibilité (RGAA), afin d'adapter la formation interne de la sécurité aux personnes handicapées.

---

## 3. Pièges classiques à éviter absolument

1. **CSPN vs ISO 27001 :** la **CSPN** (évaluée par un **CESTI** agréé ANSSI, ~25 j/h) certifie **un produit précis (TOE)** avec sa **cible de sécurité**, pas une entreprise entière (pour l'organisation/SMSI, c'est **ISO/IEC 27001**). Toujours poser cette nuance clairement.
2. **Cohérence EBIOS RM :** chaque étape des scénarios stratégiques (Atelier 3) et opérationnels (Atelier 4 : *Connaître / Rentrer / Trouver / Exploiter*) doit être **justifiée par une faille relevée dans le socle (Atelier 1b)**.
3. **Plan d'action C4 :** doit impérativement couvrir les **4 cases** (*Technique / Organisationnel* × *Correctif / Préventif*) **et** les **interactions avec le SI** (BDD, annuaire, API, réseau).
4. **C8 :** ne pas oublier les **opportunités technologiques** en plus de la veille vulnérabilités et juridique (RGPD, NIS2, CRA, LPM).
5. **C11 (RGAA) :** ne jamais l'oublier dans BC02 ! Citer **RGAA 4.1** (POUR : Perceptible, Utilisable, Compréhensible, Robuste) avec des mesures concrètes sur les slides, vidéos, quiz et labs (jamais de code en image, contrastes ≥ 4,5:1, sous-titres, pas d'info uniquement par la couleur, navigation clavier, temps majoré).

---

## 4. Mes projets réels (exemples mobilisables à l'oral)

- **Méthodologie d'Audit** : plans d'audit, check-lists pré-audit, analyses d'écarts ANSSI/ISO 27001, Nessus, Burp Suite.
- **EBIOS RM** : ateliers 1 à 4 complets sur le cas industriel *MetalTech Solutions*.
- **DevSecOps** : pipeline CI GitHub Actions avec **Bandit** (SAST Python) et **Trivy** (SCA images Docker) + rapport d'audit.
- **Développement sécurisé** : PHP MVC (PDO requêtes préparées, entités immutables, sessions) et Symfony (Doctrine, Twig, CSRF, Voters).
- **Pentest** : rapport complet d'injection SQL d'authentification (Root-Me).
- **Stratégie SI & Législation** : ISO 38500, ISO 27001, RGPD, PCA/PRA, LPM, NIS2, gestion des non-conformités.
