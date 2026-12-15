# Sujet 1 | Bloc 2 — Mettre en place une politique de sécurisation des applications

> Source : [`esdid262bloc2sujet1.pdf`](esdid262bloc2sujet1.pdf) (6 pages)  
> Candidat : **MASIA Antoine**  
> Client fictif : **SecureDev** (développement web & mobile)  
> Restitution attendue : **support de formation / présentation orale** (PowerPoint / Google Slides)

---

## Contexte

Tu es **consultant cybersécurité** pour **SecureDev**, spécialisée dans le développement d’applications web et mobiles. Un audit récent a révélé des **failles majeures dans les processus de développement**.

Mission : proposer un **support de formation** à destination des développeurs, appuyé sur 3 annexes :

1. Résultats d’une enquête de niveau des collaborateurs  
2. Cartographie / inventaire des applications critiques  
3. Rapport d’audit de sécurité simplifié  

---

## Sujet

Proposer un support de formation **clair, concis et justifié** (arguments techniques + organisationnels), **spécifique à SecureDev**, contenant obligatoirement :

1. **Rappel des objectifs de sécurité** de l’entreprise  
2. **Principaux protocoles de développement** du référentiel « développeur sécurité »  
3. **Résolution des dernières failles connues**  
4. **Outils d’automatisation** des tests de sécurité à chaque étape d’un projet  
5. **Planning** détaillant thématiques et objectifs des ateliers à venir  

Liberté d’utiliser schémas / diagrammes. Ce support sert à la **présentation orale devant le jury**.

### Consignes

- Renommer les travaux avec **nom et prénom**
- Pas de dépôt après le temps imparti

---

## Annexe 1 — Enquête de compétences

| Niveau | Description | Effectif | Besoin formation |
|---|---|---|---|
| **Débutant** | Bases sécu ; peu familier Security by Design / outils | **15** | À définir (socle) |
| **Intermédiaire** | Concepts applicatifs ; bases outils (ex. SonarQube) | **25** | À définir (pratique + automatisation) |
| **Avancé** | Standards + expérience mise en œuvre de politiques | **10** | À définir (spécialisation / Champions) |

**Total : 50 collaborateurs.** Majorité intermédiaire. Lacunes : pratiques avancées + **automatisation des tests**. Homogénéiser le socle ; offrir une spécialisation aux avancés.

---

## Annexe 2 — Rapport d’audit (failles)

| # | Faille | Criticité | Impact |
|---|---|---|---|
| 1 | Absence de **MFA** pour les administrateurs | **Élevée** | Compromission de comptes sensibles si vol de mot de passe |
| 2 | **Injections SQL** sur plusieurs API exposées | **Critique** | Compromission BDD, perte / modification de données |
| 3 | Faiblesses dans la **gestion des droits d’accès** utilisateurs finaux | **Moyenne** | Accès non nécessaire / non autorisé à des données sensibles |
| 4 | Absence de **tests de sécurité automatisés** dans le cycle de développement | **Moyenne** | Failles non détectées avant la mise en production |

Conclusion audit : plusieurs failles critiques / élevées → attention immédiate + pratiques durables.

---

## Annexe 3 — Inventaire des applications critiques

| Application | Description | Vulnérabilités liées |
|---|---|---|
| **A — Portail utilisateur** | Gestion des informations utilisateurs | Absence MFA · Absence validation des entrées (risque SQLi) |
| **B — API données clients** | API exposée aux clients externes | Manque de contrôle d’accès |
| **C — Outil interne projets** | Gestion de projets | Manque de tests de sécurité automatiques |

### Flux

- **A ↔ B** : accès aux données client → contrôles d’accès + validation des entrées  
- **C ↔ B** : accès données de projet → accès sécurisé + surveillance continue  

---

## Mapping compétences RNCP (C6 → C11)

| Compétence | Attendus dans ce sujet |
|---|---|
| **C6** | Objectifs / politique de sécurisation applicative SecureDev |
| **C7** | Référentiel « développeur sécurité » + protocoles + résolution failles + outils CI/CD |
| **C8** | Veille pour éviter la réapparition des failles (stratégie long terme) |
| **C9** | Analyse des 3 niveaux (15 / 25 / 10) → groupes de formation |
| **C10** | Planning d’ateliers différenciés |
| **C11** | Accessibilité RGAA des supports / ateliers (souvent oublié ; non détaillé dans l’enquête → à proposer proactivement) |
