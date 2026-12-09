# Fiche C5 — Préparer l'entreprise à la certification (CSPN ANSSI & ISO 27001)

> **Compétence officielle (RNCP37173BC01) :** *« Préparer l'entreprise à la certification en sécurité de l'information, par une démarche d'accréditation à partir d'une norme de certification, afin de rassurer les clients et les partenaires. »*  
> **Épreuve BC01 :** *« Étude de cas portant sur une organisation qui souhaite se préparer à la **certification CSPN de l'ANSSI** en s'appuyant sur une méthodologie d'analyse de risque… »*
>
> **Sources de cours :** `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 2) (§ C ISO 27001), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ C, D), `chapitre-3` (§ F), `chapitre-4` (§ A).  
> **Complément indispensable (absent des modules) :** fonctionnement précis de la **CSPN**, du **CESTI** et de la **cible de sécurité** (source : ANSSI).

---

## 1. Ne jamais confondre les 3 termes (piège classique du jury)

| Terme | Définition | Exemple concret |
|---|---|---|
| **Certification** | Un organisme tiers indépendant atteste qu'un **produit** ou un **système de management** répond aux exigences d'un référentiel. | **CSPN** (produit), **Critères Communs** (produit), **ISO/IEC 27001** (SMSI d'une organisation) |
| **Qualification** | Recommandation officielle de l'**ANSSI** attestant de la robustesse d'un produit ou de la compétence d'un prestataire de services. | **PASSI** (audit), **PRIS** (réponse incident), **SecNumCloud** (cloud) |
| **Accréditation** | Reconnaissance formelle de la compétence et de l'impartialité de **l'organisme évaluateur lui-même** (en France par le **COFRAC**). | Le COFRAC accrédite un organisme certificateur ISO 27001 ; l'ANSSI agrée un **CESTI** pour la CSPN |

---

## 2. Tout savoir sur la CSPN (Certification de Sécurité de Premier Niveau)

### Qu'est-ce que c'est ?
- Certification française délivrée par l'**ANSSI** pour un **produit de sécurité ou un produit IT** (logiciel, application, pare-feu, boîtier, composant cryptographique…).
- **Alternative agile aux Critères Communs** (ISO/IEC 15408, niveaux EAL1–EAL7) : plus rapide et moins coûteuse, réalisée **en temps et effort contraints** (environ **25 jours-homme** d'évaluation, pouvant être majorés pour la cryptographie).
- L'évaluation est conduite par un laboratoire indépendant agréé par l'ANSSI : un **CESTI** (*Centre d'Évaluation de la Sécurité des Technologies de l'Information*).

### Comment se déroule une évaluation CSPN ?
1. **Définition de la TOE (*Target of Evaluation*)** : version exacte du produit, périmètre fonctionnel, environnement d'exécution.
2. **Rédaction de la Cible de Sécurité (*Security Target*)** par le commanditaire (avec l'aide de l'expert sécurité) :
   - Description du produit et de son environnement ;
   - **Biens sensibles** à protéger ;
   - **Menaces** identifiées (directement issues de l'analyse **EBIOS RM** !) ;
   - **Hypothèses** sur l'environnement d'exploitation (ex. administrateur de confiance, réseau cloisonné) ;
   - **Fonctions de sécurité** implémentées pour contrer les menaces (authentification, chiffrement, contrôle d'accès, journalisation…).
3. **Évaluation par le CESTI** :
   - Vérification de conformité entre le produit livré, sa documentation et la cible de sécurité ;
   - **Tests d'intrusion / recherche de vulnérabilités** en boîte noire ou grise dans le temps imparti (évaluation de la résistance à un attaquant de niveau basique/modéré) ;
   - Contrôle cryptographique si applicable (aligné sur le RGS / guides ANSSI).
4. **Rapport d'évaluation → Décision de l'ANSSI** : délivrance (ou refus) du **certificat CSPN**, publié au catalogue de l'ANSSI.
5. **Maintien** : toute mise à jour majeure peut nécessiter une réévaluation ou un suivi de maintenance.

---

## 3. La nuance clé à valoriser devant le jury

L'énoncé RNCP parle d'une *« organisation qui souhaite se préparer à la certification CSPN de l'ANSSI »*. Or :
- La **CSPN** certifie **un produit précis** (une application, un logiciel métier, un module), **pas une entreprise entière**.
- Si l'entreprise veut certifier son **organisation / son SMSI**, le référentiel adapté est **ISO/IEC 27001** (complété par ISO 27002).
- Les deux sont **complémentaires** : ISO 27001 prouve que l'entreprise maîtrise sa gouvernance sécurité, la CSPN prouve que son produit clé a été évalué par un CESTI agréé ANSSI.

Savoir poser cette distinction d'entrée montre immédiatement au jury un niveau **Expert (Niveau 7)**.

---

## 4. Feuille de route de préparation à la CSPN (étapes C5)

| Étape | Action | Livrable |
|---|---|---|
| **1. Cadrage TOE** | Figer le produit, sa version exacte et son environnement cible | Note de cadrage TOE |
| **2. Analyse de risque** | Conduire **EBIOS RM** pour qualifier biens sensibles, menaces et hypothèses | Dossier EBIOS RM |
| **3. Cible de sécurité** | Rédiger la cible de sécurité et la documentation d'installation/administration sécurisée | Cible de sécurité + guides utilisateur/admin |
| **4. Audit à blanc (pré-audit)** | Réaliser un audit technique interne ou PASSI (code, config, pentest) | Rapport d'audit & analyse d'écarts |
| **5. Remédiation** | Exécuter le plan d'action (C4) et vérifier chaque correctif | PV de contre-audit |
| **6. Dépôt & Évaluation CESTI** | Choisir un CESTI agréé, déposer le dossier à l'ANSSI, accompagner les échanges techniques | Certificat CSPN ANSSI |
| **7. Maintien** | Gérer les vulnérabilités post-certification et les montées de version | Processus de veille & maintien (lien BC02) |

---

## 5. Rappel express : ISO/IEC 27001 (`Stratégie-SI ch.2 § C`)

Si le jury interroge sur la certification **d'organisation** :
- Norme internationale pour un **SMSI** (Système de Management de la Sécurité de l'Information) ;
- Basée sur l'amélioration continue (**PDCA** : Plan–Do–Check–Act) ;
- Repose sur une analyse de risques (EBIOS RM ou ISO 27005), une **Déclaration d'Applicabilité (DdA / SoA)** et les **93 mesures** de l'Annexe A (alignées sur ISO/IEC 27002:2022) ;
- Certifiée par un organisme tiers accrédité COFRAC (cycle de 3 ans avec audits de surveillance annuels).
