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
