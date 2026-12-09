# Fiche C6 — Définir une politique de sécurité des applications

> **Compétence officielle (RNCP37173BC02) :** *« Définir une politique de sécurité des applications du système d'information adaptée à l'activité de l'entreprise, à l'aide des différents acteurs et procédures existantes, afin de répondre à ses enjeux. »*
>
> **Sources de cours :** `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 1) (gouvernance), `chapitre-2` (ISO 38500, RGPD, ISO 27001), `chapitre-6` (politique de sécurité SI, PCA/PRA), `chapitre-7` (gestion des non-conformités), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 3) (gouvernance cyber), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) (ANSSI).

---

## 1. De la PSSI à la Politique de Sécurité Applicative

- **PSSI (Politique de Sécurité des Systèmes d'Information)** : document stratégique validé par la direction qui fixe la vision, les **enjeux**, les **principes**, les **règles** et les **responsabilités** pour protéger les actifs informationnels (DICT : Disponibilité, Intégrité, Confidentialité, Traçabilité).
- **Politique de sécurité des applications** : déclinaison opérationnelle de la PSSI pour tout le parc applicatif (web, mobile, API, SaaS, logiciels internes) et tout son cycle de vie (conception → développement → tests → déploiement → maintenance → décommissionnement).

**Références reconnues :**
- **ANSSI** — *Guide d'élaboration d'une PSSI* et *Guide d'hygiène informatique* ;
- **ISO/IEC 27001** (clause 5.2 Politique) et **ISO/IEC 27002:2022** (notamment mesures 8.25 Cycle de vie de développement sécurisé, 8.26 Exigences de sécurité applicative, 8.27 Architecture sécurisée, 8.28 Codage sécurisé, 8.29 Tests de sécurité, 8.31 Séparation des environnements) ;
- **ISO 38500** (`Stratégie-SI ch.2 § A`) : gouvernance IT (Responsabilité, Stratégie, Acquisition, Performance, Conformité, Comportement humain) ;
- **OWASP SAMM** (*Software Assurance Maturity Model*) et **NIST SSDF** (SP 800-218) pour piloter la maturité logicielle.

---

## 2. Les acteurs à associer (`Stratégie-SI ch.1 & ch.6`)

Une politique rédigée seul dans un coin n'est jamais appliquée. Elle se co-construit avec :

| Acteur | Rôle dans la politique applicative |
|---|---|
| **Direction générale** | Sponsorise, valide, signe et alloue le budget (légitimité) |
| **RSSI / Expert sécurité** | Pilote la rédaction, aligne sur les risques et les normes, contrôle l'application |
| **DSI / Direction technique** | Assure la faisabilité technique et l'intégration dans les projets |
| **Lead Devs / Architectes / Ops** | Valident le réalisme des règles au quotidien (CI/CD, frameworks, déploiement) |
| **DPO / Juridique** | Vérifie la conformité **RGPD** (*Privacy by Design*), contrats sous-traitants, NIS2 |
| **Métiers / Product Owners** | Expriment la criticité des applications et les contraintes de disponibilité |
| **RH / Formation** | Coordonne le plan de formation et la sensibilisation *(lien C9–C11)* |

---

## 3. Structure type d'une Politique de Sécurité Applicative

1. **Objet, contexte et enjeux métier** : pourquoi cette politique existe (résultats d'audits passés, obligations RGPD/NIS2/clients, protection des données et de l'activité).
2. **Périmètre et classification des applications** : toutes les applis internes, externes et développées par des tiers, classées par criticité (ex. Niveau 1 Critique / Niveau 2 Sensible / Niveau 3 Standard selon la cartographie applicative et DICT).
3. **Principes directeurs** (alignés ANSSI `Méthodologie-Audit ch.4 § B`) :
   - *Security by Design* & *Privacy by Design* ;
   - Moindre privilège ;
   - Défense en profondeur ;
   - Séparation des responsabilités et des environnements (Dev / Recette / Prod) ;
   - Traçabilité des actions.
4. **Exigences obligatoires par domaine** :
   - **Développement** : respect du référentiel « Développeur Sécurité » *(C7)*, revue de code obligatoire, gestion des secrets hors code ;
   - **Tests et mise en production** : SAST/SCA/DAST obligatoires, **Go/No-Go sécurité** avant MEP, pentest annuel sur les applis critiques ;
   - **Gestion des vulnérabilités (SLA)** : ex. Critique < 48 h, Élevée < 7 j, Moyenne < 30 j, Faible < 90 j ;
   - **Accès & identités** : authentification forte (MFA), pas de compte partagé, revue périodique des droits ;
   - **Continuité & résilience** : intégration dans le **PCA / PRA** (`Stratégie-SI ch.6`), sauvegardes testées ;
   - **Sous-traitance & tiers** : clauses sécurité dans les contrats, exigences sur les API et prestataires (`Stratégie-SI ch.5`).
5. **Gouvernance, exceptions et cycle de vie** :
   - Processus de **dérogation** (temporaire, justifiée, validée par le RSSI + direction avec mesure compensatoire) ;
   - Contrôles et audits réguliers (`Stratégie-SI ch.7`) ;
   - Indicateurs (KPI) et **revue annuelle** (roue de Deming **PDCA**).

---

## 4. Comment l'adapter à l'entreprise dans une étude de cas

Ne jamais réciter une PSSI générique. Toujours la **relier aux 3 données d'entrée du sujet BC02** :
- **Résultats d'audits** → les règles les plus strictes visent les failles réellement trouvées ;
- **Cartographie applicative** → exigences proportionnées à la criticité des applis exposées Internet vs internes ;
- **Procédures et maturité existantes** → déploiement progressif (on ne bloque pas toute la prod du jour au lendemain : phase pilote puis généralisation).
