# Fiche C10 — Sensibiliser et former les équipes (Plan de formation & Security by Design)

> **Compétence officielle (RNCP37173BC02) :** *« Sensibiliser et former les équipes, à un niveau approprié, aux meilleures pratiques de sécurité, risque et conformité à travers un plan de formation, afin d'améliorer leur niveau de compréhension des problématiques de sécurité informatique. »*
>
> **Épreuve BC02 :** *« Étude de cas portant sur une entreprise qui souhaite **former ses développeurs** à travers des **ateliers de développements sécurisés** et notamment sur le **Security by Design**… »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) (§ D Sensibilisation à la cybersécurité selon l'ANSSI), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 6) (formation PCA/PRA), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 1) (§ C).  
> **Compléments :** modèle d'évaluation **Kirkpatrick**, programme **Security Champions**, pédagogie par ateliers pratiques.

---

## 1. Principes de sensibilisation selon l'ANSSI (`Méthodologie-Audit ch.4 § D`)

La sensibilisation vise à :
- Développer une **culture de sécurité** (évangéliser, donner envie, ne pas culpabiliser) ;
- **Réduire les erreurs humaines** ;
- Améliorer la **détection et la réaction** face aux incidents ;
- Favoriser l'**adhésion** aux règles et procédures (PSSI C6 et référentiel C7).

**Différenciation par public recommandée par l'ANSSI :**
1. **Sensibilisation générale** pour tous les collaborateurs (hygiène, phishing, mots de passe, RGPD) ;
2. **Formation technique ciblée** pour les développeurs, administrateurs et Ops ;
3. **Actions spécifiques** pour les décideurs, managers et Product Owners (risques, conformité, arbitrage coût/risque).

---

## 2. Architecture d'un plan de formation complet

Un plan de formation crédible devant le jury contient toujours **7 éléments** :
1. **Objectifs pédagogiques** mesurables (liés aux lacunes de C9 et aux failles d'audit) ;
2. **Publics cibles et parcours différenciés** (groupes issus de la matrice C9) ;
3. **Programme détaillé des modules et ateliers** (contenus, formats, durées) ;
4. **Modalités pédagogiques** (privilégier la **pratique** pour les développeurs !) ;
5. **Planning de déploiement** (compatible avec les sprints / la production) ;
6. **Ressources et budget** (formateur interne/externe, plateformes de labs, temps dégagé) ;
7. **Évaluation de l'efficacité et suivi** (indicateurs + maintien dans le temps).

---

## 3. Formats pédagogiques qui marchent avec des développeurs

Les slides théoriques de 3 heures ne changent pas les habitudes de code. Privilégier :
- **Ateliers pratiques *Attack & Fix*** (demi-journée) : les devs exploitent une faille réelle (ex. SQLi, XSS, IDOR) sur un environnement de bac à sable (**OWASP Juice Shop**, **WebGoat**, **DVWA**, **Root-Me**), puis la corrigent dans le code ;
- **Atelier *Security by Design* & Threat Modeling** : à partir d'une vraie fonctionnalité de l'entreprise, dessiner l'architecture et lister les menaces (**STRIDE**) + contre-mesures ;
- **Revues de code collectives (*Secure Code Review*)** : analyser ensemble des extraits anonymisés issus des audits internes ;
- **CTF interne (Capture The Flag)** : ludique, fédérateur, idéal en clôture de trimestre ;
- **Micro-learning / *Lunch & Learn*** (30–45 min mensuels) : un sujet ciblé (ex. gestion des secrets, nouvelle CVE de la veille C8) ;
- **Onboarding sécurité** : parcours obligatoire pour tout nouvel arrivant.

---

## 4. Pérenniser : le réseau de *Security Champions*

Un RSSI ou expert sécurité seul ne peut pas être derrière chaque développeur.
- **Principe** : désigner **1 développeur volontaire par équipe/squad** comme relais sécurité.
- **Rôle** : participe aux revues de code sensibles, aide au threat modeling, remonte les difficultés terrain, relaie la veille C8.
- **Condition de succès** : du **temps officiellement dédié** (ex. 10 % / 0,5 jour par semaine), une formation avancée et une reconnaissance managériale.

---

## 5. Mesurer l'efficacité : modèle de Kirkpatrick & KPI

Pour prouver à la direction que le budget formation sert à quelque chose, évaluer à **4 niveaux (Kirkpatrick)** :

| Niveau | Ce qu'on mesure | Outil / KPI concret |
|---|---|---|
| **1. Réaction** | Satisfaction et pertinence perçue | Questionnaire à chaud (objectif : > 4/5) + taux de participation (> 90 %) |
| **2. Apprentissage** | Acquisition des connaissances | Quiz avant / après formation + réussite aux challenges labs |
| **3. Comportement** | Application réelle au quotidien | Taux d'utilisation de la check-list PR, adoption du référentiel C7, baisse des alertes SAST sur les nouvelles PR |
| **4. Résultats** | Impact sécurité pour l'entreprise | **Baisse du nombre de vulnérabilités critiques/hautes** à l'audit suivant, réduction du temps moyen de correction (MTTR) |
