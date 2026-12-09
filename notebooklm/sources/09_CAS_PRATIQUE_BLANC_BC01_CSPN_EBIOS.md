# SOURCE 09 — Cas pratique complet BC01 : Audit, EBIOS RM & Préparation CSPN (MedVault Sign)

---

# Cas pratique blanc BC01 — Audit de sécurité & Préparation CSPN (EBIOS RM)

> **Objectif de ce fichier :** modèle complet, de bout en bout, aligné sur l'énoncé officiel du **BC01** (*« Étude de cas portant sur une organisation qui souhaite se préparer à la certification CSPN de l'ANSSI en s'appuyant sur une méthodologie d'analyse de risque afin de qualifier les enjeux, les menaces des applications du SI »*).  
> Le jour de l'épreuve, il suffit de reprendre exactement cette **trame en 5 parties (C1 → C5)** et d'y injecter les données du sujet réel.

---

## 0. Contexte du cas blanc (scénario réaliste)

- **Organisation :** **MedVault SAS**, éditeur français de logiciels SaaS (65 salariés, 15 développeurs).
- **Produit ciblé (TOE) :** **MedVault Sign v2.4**, un portail web + API REST permettant aux cliniques de stocker, signer électroniquement et partager des dossiers médicaux (données de santé sensibles).
- **Stack technique :** front React, API PHP 8.2 / Symfony + quelques anciens modules PHP natifs, base PostgreSQL, conteneurs Docker hébergés sur un cloud français.
- **Objectif business :** un grand groupe hospitalier exige une **certification CSPN de l'ANSSI** sur le produit *MedVault Sign* sous 9 mois pour signer un contrat majeur.
- **Précision méthodologique posée d'entrée :** la **CSPN** certifie **le produit** (*MedVault Sign v2.4*), et non l'entreprise entière (pour le SMSI de MedVault SAS, on complétera ultérieurement par **ISO/IEC 27001**).

---

## 1. Plan d'audit (Compétence C1)

*(Structuré selon la fiche de préparation vue dans `12-cours-de-reference/01-methodologie-audit.md` (Ch. 5 § A))*

| Rubrique | Détail |
|---|---|
| **Commanditaire & Contact** | MedVault SAS — Direction Technique (CTO) et RSSI |
| **Motif & Objectifs** | Pré-audit technique avant dépôt de dossier **CSPN** : identifier les failles exploitables, mesurer les écarts aux bonnes pratiques ANSSI / OWASP ASVS L2 et produire un plan d'action priorisé |
| **Périmètre INCLUS** | Portail web `https://preprod.medvault-sign.fr`, API REST `/api/v2/*`, code source PHP/Symfony + module legacy, images Docker et configuration Nginx/PostgreSQL (environnement **préproduction iso-production**) |
| **Périmètre EXCLUS** | Environnement de production (continuité des soins), postes bureautiques des salariés, infrastructure physique de l'hébergeur cloud, attaques de type DoS/DDoS ou ingénierie sociale |
| **Approche & Méthodes** | **Boîte grise** (comptes médecin, patient, admin + schéma d'architecture) complétée par une **revue boîte blanche** du code source critique (authentification, signature, contrôle d'accès) |
| **Outils prévus** | **Nessus** (infra/systèmes), **Burp Suite / OWASP ZAP** (audit web/API), **Semgrep / SonarQube** (SAST), **Trivy** (images Docker & dépendances) |
| **Moyens & Ressources** | 2 auditeurs sécurité (1 pentesteur web + 1 auditeur architecture/code) — **10 jours-homme** |
| **Planning & Jalons** | S1 : réunion de lancement + collecte + analyse EBIOS RM · S2 : tests techniques & revue de code · S3 : analyse des résultats, rapport final et restitution |
| **Contraintes & Cadre légal** | Tests autorisés lundi–vendredi 09h–18h · Convention d'audit signée (Code pénal art. 323-1 STAD) · Données de test **anonymisées** (RGPD) · Clause de confidentialité (NDA) · Procédure d'arrêt d'urgence (*kill switch*) |

---

## 2. Analyse de risque EBIOS RM & Audit technique (Compétence C2)

*(Trame exacte des 5 ateliers : `12-cours-de-reference/02-ebios-rm-metaltech.md` + Atelier 5)*

### 2.1 Atelier 1 — Cadrage, Valeurs Métier et Socle de sécurité

| Valeur Métier (VM) | Biens Supports (BS) | Événement Redouté (ER) | Critère | Gravité (1–4) | Justification |
|---|---|---|---|---|---|
| **VM1 :** Dossiers médicaux des patients | Base PostgreSQL, API `/api/v2/records`, stockage objet | Divulgation massive de données de santé (fuite / exfiltration) | **C** | **4 (Critique)** | Données sensibles RGPD (art. 9), notification CNIL 72 h, perte de confiance et rupture de contrats |
| **VM2 :** Processus de signature électronique | Module PHP legacy de signature, gestionnaire de clés | Falsification d'un document signé ou usurpation d'identité médecin | **I / T** | **4 (Critique)** | Perte de valeur probante, responsabilité juridique, échec garanti à la CSPN |
| **VM3 :** Disponibilité du portail cliniques | Reverse proxy Nginx, conteneurs Docker, BDD | Indisponibilité prolongée (> 24 h) du portail (ransomware / sabotage) | **D** | **3 (Importante)** | Perturbation des soins, pénalités SLA, atteinte à l'image |

**Évaluation du socle de sécurité (Atelier 1b — grille ANSSI 0 à 3) :**

| Mesure d'hygiène ANSSI | Score (0–3) | Preuves techniques constatées |
|---|---|---|
| 1. Authentification & comptes | **1 / 3** | Mots de passe 8 caractères sans MFA sur l'interface d'administration |
| 2. MCO / Mises à jour | **1 / 3** | Images Docker non reconstruites depuis 14 mois (Trivy : 12 CVE critiques OS/librairies) |
| 3. Sauvegardes | **2 / 3** | Sauvegardes quotidiennes chiffrées, mais jamais testées en restauration |
| 4. Accès privilégiés & segmentation | **1 / 3** | Compte applicatif PostgreSQL dispose des droits `SUPERUSER` ; préprod et prod partagent le même réseau VPC |

### 2.2 Atelier 2 — Sources de risque (SR / OV)

| Source de Risque (SR) | Objectif Visé (OV) | Motivation (1–4) | Ressources (1–4) | Retenu ? |
|---|---|---|---|---|
| **SR1 :** Cybercriminel opportuniste / groupe ransomware | Exfiltrer les données de santé pour extorsion / revente | 3 (Forte) | 3 (Organisation) | **Oui** |
| **SR2 :** Utilisateur malveillant / compte médecin compromis | Accéder aux dossiers d'autres cliniques ou falsifier une signature | 2 (Modérée) | 2 (Petit groupe) | **Oui** |
| **SR3 :** Concurrent peu scrupuleux | Décrédibiliser MedVault avant le contrat hospitalier | 2 (Modérée) | 2 (Petit groupe) | Secondaire |

### 2.3 Atelier 3 — Scénario stratégique prioritaire

- **Titre :** *« Exfiltration de la base patients via le module legacy »*
- **SR / OV :** SR1 (Cybercriminel) → Exfiltration des dossiers médicaux (VM1, ER Gravité 4)
- **Chemin d'attaque :**

| Étape | Description | Justification par le socle (Atelier 1b) |
|---|---|---|
| **L'Entrée** | Exploitation d'une faille applicative (SQLi) sur le module PHP legacy exposé sur Internet | Absence de revue de code et de SAST ; ancien module non migré sous Symfony |
| **Le Chemin** | Utilisation du compte BDD applicatif sur-privilégié pour lire toutes les tables et récupérer les empreintes admin | Compte PostgreSQL `SUPERUSER` (score 1/3) + absence de MFA admin (score 1/3) |
| **L'Impact** | Exfiltration complète de la table `patients_records` puis demande de rançon | Absence de détection d'exfiltration / logs non centralisés |

### 2.4 Atelier 4 — Scénario opérationnel (Événements Élémentaires)

| Code EE | Phase | Actif support | Mode opératoire (audit technique) | Vulnérabilité du socle |
|---|---|---|---|---|
| **EE.1** | CONNAÎTRE (Accès initial) | Endpoint `/legacy/search.php` | Détection via **Burp Suite** d'une injection SQL sur le paramètre `patient_id` | Concaténation SQL directe sans requête préparée |
| **EE.2** | RENTRER (Latéralisation) | API `/api/v2/records/{id}` | Test d'autorisation (IDOR) : un compte clinique A lit le dossier d'une clinique B | Contrôle d'accès vérifie l'authentification mais pas l'appartenance tenant |
| **EE.3** | TROUVER (Élévation) | Base PostgreSQL / Console Admin | Extraction de la table `users` (hash MD5 hérité) + connexion admin sans MFA | Compte BDD `SUPERUSER`, hachage faible, absence de MFA |
| **EE.4** | EXPLOITER (Impact) | Base `patients_records` | Dump complet et exfiltration HTTPS vers un serveur externe | Aucun filtrage de sortie ni alerte SIEM sur volume anormal |

- **Vraisemblance évaluée :** **4 / 4 (Maximale)** → faille exposée Internet, exploitable avec des outils publics sans authentification.

---

## 3. Analyse des écarts & Extrait du rapport d'audit (Compétence C3)

### 3.1 Synthèse managériale (extrait)
- **Constat global :** en l'état, *MedVault Sign v2.4* **ne peut pas passer la CSPN** (2 vulnérabilités critiques immédiatement exploitables par un CESTI dès les premiers jours d'évaluation).
- **Points positifs :** les nouveaux modules développés sous **Symfony** utilisent Doctrine (requêtes préparées) et Twig (échappement XSS), et le chiffrement TLS 1.3 est correctement configuré.
- **Top 3 des urgences :** (1) corriger la SQLi du module legacy, (2) corriger l'IDOR multi-tenant de l'API, (3) activer le MFA admin et réduire les droits du compte PostgreSQL.

### 3.2 Tableau des écarts aux référentiels

| ID | Référentiel | Exigence | État constaté | Statut | Criticité |
|---|---|---|---|---|---|
| **EC-01** | OWASP ASVS V5 / ANSSI | Requêtes paramétrées sur toutes les interactions BDD | SQLi prouvée sur `/legacy/search.php` (Burp Suite) | **Non conforme** | **Critique** |
| **EC-02** | OWASP ASVS V4 / CSPN | Cloisonnement strict des données entre cliniques (contrôle d'accès) | IDOR sur `GET /api/v2/records/{id}` | **Non conforme** | **Critique** |
| **EC-03** | ANSSI Hygiène #16 & #22 | MFA sur les accès d'administration + hachage fort (Argon2id) | Admin sans MFA ; anciens comptes encore en MD5 | **Non conforme** | **Élevée** |
| **EC-04** | ANSSI Hygiène #10 / MCO | Composants et images maintenus à jour | 12 CVE critiques remontées par **Trivy** sur l'image Docker | **Partiellement conforme** | **Élevée** |
| **EC-05** | ISO 27002 § 8.15 / CSPN | Journalisation des accès sensibles, centralisée et intègre | Logs locaux dans le conteneur, non centralisés | **Partiellement conforme** | **Moyenne** |
| **EC-06** | ANSSI TLS | Chiffrement des flux en transit | TLS 1.3 + HSTS actifs | **Conforme** | — |

### 3.3 Exemple de fiche de vulnérabilité (modèle `chapitre-5 § D`)
- **ID :** `VULN-01` — Injection SQL non authentifiée sur le module legacy (`CWE-89` · `OWASP A03:2021`)
- **Actif :** `GET /legacy/search.php?patient_id=`
- **Cotation :** **Critique — CVSS v3.1 : 9.8** (Gravité 4 × Vraisemblance 4)
- **Preuve (PoC) :** l'envoi de `patient_id=1' UNION SELECT username,password FROM users-- -` dans Burp Suite renvoie la liste des comptes administrateurs.
- **Cause racine :** requête SQL construite par concaténation dans un ancien module non couvert par Doctrine, absence de SAST en CI et de revue de code.
- **Recommandation :** migrer le endpoint sous Symfony/Doctrine (ou PDO requêtes préparées), restreindre le compte PostgreSQL au moindre privilège, ajouter Semgrep en CI.

---

## 4. Plan d'action correctif et préventif (Compétence C4 — Atelier 5 EBIOS RM)

| ID | Lien | Action | Nature | Priorité / Délai | Responsable | Indicateur de vérification (KPI) |
|---|---|---|---|---|---|---|
| **ACT-01** | VULN-01 / EC-01 | Réécrire `/legacy/search.php` en requêtes préparées PDO (ou migrer sous Symfony) | **Tech. / Corr.** | **P1 — J+7** | Lead Dev | Contre-audit Burp négatif + test unitaire SQLi |
| **ACT-02** | EC-02 | Implémenter un Voter Symfony vérifiant `record.clinic == user.clinic` sur toute l'API | **Tech. / Corr.** | **P1 — J+10** | Lead Dev | Tests d'intégration multi-tenant 100 % verts |
| **ACT-03** | EC-03 | Activer MFA (TOTP) pour tous les admins + migration forcée des hash MD5 vers Argon2id | **Tech. / Corr.** | **P1 — J+15** | Dev / Admin Sys | 100 % admins MFA ; 0 hash MD5 en base |
| **ACT-04** | Socle 1b | Retirer `SUPERUSER` au compte BDD applicatif (SELECT/INSERT/UPDATE/DELETE uniquement) + cloisonner VPC prod/préprod | **Tech. / Prév.** | **P2 — M+1** | Admin Sys / Ops | Audit droits PostgreSQL conforme |
| **ACT-05** | EC-04 | Reconstruire images Docker sur base minimale à jour + intégrer **Trivy & Semgrep** bloquants en CI/CD | **Tech. / Prév.** | **P2 — M+1** | DevSecOps | 0 CVE critique/haute en CI |
| **ACT-06** | EC-05 | Centraliser les logs d'authentification et d'accès dossiers hors conteneur (rétention 6 mois) | **Tech. / Prév.** | **P2 — M+2** | Ops / RSSI | 100 % événements critiques tracés et alertés |
| **ACT-07** | Causes racines | Rédiger la politique sécurité applicative, le référentiel développeur et former les 15 devs *(lien BC02)* | **Org. / Prév.** | **P3 — M+3** | RSSI / CTO | Référentiel publié, > 90 % devs formés |
| **ACT-08** | Socle 1b | Planifier des tests semestriels de restauration de sauvegardes (PRA) | **Org. / Prév.** | **P3 — M+3** | Ops | PV de test PRA semestriel valide |

- **Risque résiduel après P1–P2 :** la vraisemblance du scénario d'exfiltration passe de **4/4 à 1/4** (risque résiduel ramené dans la zone acceptable, validé par la direction).

---

## 5. Feuille de route vers la certification CSPN (Compétence C5)

### 5.1 Ébauche de Cible de Sécurité (*Security Target*) pour *MedVault Sign v2.5*
- **TOE :** *MedVault Sign v2.5* (portail web + API REST v2 + module de signature, hors code legacy supprimé).
- **Biens sensibles :** dossiers médicaux, clés privées de signature, identifiants et sessions utilisateurs, journaux d'audit.
- **Menaces couvertes :** accès non autorisé multi-tenant, injection applicative, usurpation d'identité admin, altération de documents signés ou de logs *(issues d'EBIOS RM)*.
- **Hypothèses d'environnement :** hébergement cloud sécurisé et cloisonné, administrateurs de confiance, gestion physique hors périmètre produit.
- **Fonctions de sécurité évaluées par le CESTI :** authentification forte (MFA + Argon2id), contrôle d'accès RBAC/multi-tenant, chiffrement TLS 1.3 & stockage chiffré, signature électronique conforme RGS, journalisation intègre.

### 5.2 Planning de préparation sur 9 mois

| Phase | Période | Activités | Livrable |
|---|---|---|---|
| **1. Remédiation P1–P2** | M1–M2 | Correction des 4 non-conformités critiques/élevées + durcissement | Version candidate `v2.5-rc1` |
| **2. Documentation CSPN** | M3–M4 | Rédaction finale de la **cible de sécurité**, guides d'installation et d'administration sécurisée | Dossier documentaire CSPN |
| **3. Audit à blanc (PASSI)** | M5 | Contre-audit complet (boîte grise + code + crypto) pour lever tout risque de rejet | PV de contre-audit vierge de critique/haute |
| **4. Évaluation CESTI** | M6–M8 | Dépôt ANSSI, évaluation par le **CESTI agréé** (~25 jours-homme), réponses aux questions techniques | Rapport d'évaluation CESTI |
| **5. Certification & Maintien** | M9+ | Décision et publication du **certificat CSPN ANSSI** ; maintien via veille CVE *(BC02)* | **Certificat CSPN** + processus MCO |
