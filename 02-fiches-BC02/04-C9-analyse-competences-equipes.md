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
