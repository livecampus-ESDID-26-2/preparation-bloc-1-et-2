# Template BC02 — Politique de sécurisation, Référentiel, Veille & Formation

> **Mode d'emploi :** duplique ce fichier, remplace tous les `[...]` à partir des 3 données d'entrée du sujet (enquête, cartographie, audits), puis passe la check-list `08-checklists-rendu.md`.

---

## 0. Synthèse des données d'entrée du sujet

- **Entreprise & contexte :** `[Nom, secteur, taille, enjeux métier]`
- **Cartographie applicative (résumé) :**

| Application | Criticité (N1/N2/N3) | Exposition | Stack technique | Données sensibles |
|---|---|---|---|---|
| `[App 1]` | Critique (N1) | Internet | `[...]` | `[RGPD / Santé / Paiement…]` |
| `[App 2]` | Sensible (N2) | Interne | `[...]` | `[...]` |

- **Enseignements des audits passés :** `[Top 3–5 des failles récurrentes + ce qui est déjà en place]`
- **Enseignements clés de l'enquête collaborateurs :** `[Effectifs, niveaux, écarts déclaratif vs audit, volontaires Security Champions, besoins handicap signalés]`

---

## 1. Politique de Sécurité des Applications — PSSI applicative (C6)

- **Acteurs associés à la co-construction :** Direction générale (sponsor), RSSI, DSI/CTO, Lead Devs/Ops, DPO/Juridique, Métiers/PO, RH/Référent handicap.
- **Référentiels d'alignement :** ANSSI (Guide PSSI & Hygiène), ISO/IEC 27001 & 27002 (§ 8.25–8.31), OWASP SAMM.

| Domaine | Règle obligatoire (adaptée à la criticité N1/N2/N3) |
|---|---|
| **Conception (*Security by Design*)** | `[Revue d'archi + threat modeling STRIDE obligatoire sur N1]` |
| **Développement** | `[Respect référentiel C7, zéro secret en dur, revue de code obligatoire]` |
| **Tests & Go/No-Go MEP** | `[SAST/SCA bloquants en CI, DAST préprod, pentest annuel sur N1]` |
| **Gestion des vulnérabilités (SLA)** | `Critique < 48 h · Élevée < 7 j · Moyenne < 30 j · Faible < 90 j` |
| **Accès & Environnements** | `[Séparation Dev/Préprod/Prod, données anonymisées hors prod, MFA, moindre privilège]` |
| **Continuité & Tiers** | `[Intégration PCA/PRA, clauses sécurité prestataires/API]` |
| **Dérogations & Cycle de vie** | `[Dérogation temporaire < 30 j + mesure compensatoire + validation RSSI/Direction ; revue annuelle PDCA]` |

---

## 2. Référentiel « Développeur Sécurité » (C7)

- **Format :** `[Wiki interne / dépôt Git versionné, organisé par stack de la cartographie, exemples ❌/✅]`
- **Principes *Security by Design* retenus :** moindre privilège, défense en profondeur, sécurité par défaut, *fail secure*, ne jamais faire confiance aux entrées, *Privacy by Design* (RGPD art. 25).

### 2.1 Règles de codage ciblées sur nos stacks et audits
- **Injections (SQLi/XSS) :** `[Requêtes préparées PDO/ORM, échappement Twig/React, CSP]`
- **Contrôle d'accès (IDOR/RBAC) :** `[Vérification systématique côté serveur sur l'objet]`
- **Authentification & Secrets :** `[Argon2id/bcrypt, cookies HttpOnly/Secure/SameSite, Vault/secrets CI, Gitleaks]`
- **Dépendances & Composants :** `[Critères de choix : maintenance active, licence, CVE, SBOM]`

### 2.2 Protocoles de développement et de tests (S-SDLC)

| Moment | Contrôle / Outil | Règle de blocage (*Security Gate*) |
|---|---|---|
| **Local (pre-commit)** | `[Gitleaks + linter]` | Bloquant si secret détecté |
| **Pull Request** | `[Check-list PR 6 points + SAST (Semgrep/Bandit/SonarQube) + SCA (Trivy/audit)]` | 1 pair + 0 Critique/Haute |
| **Préproduction** | `[DAST (OWASP ZAP) + scan images Docker (Trivy)]` | Bloquant avant MEP |
| **Annuel / Release majeure** | `[Pentest manuel (Burp Suite / PASSI)]` | Plan de remédiation validé |

---

## 3. Dispositif de veille technique, juridique et réglementaire (C8)

*Veille filtrée par la cartographie applicative et le SBOM, débouchant toujours sur une action traçable.*

| Axe | Sources | Fréquence | Responsable | Action / Sortie |
|---|---|---|---|---|
| **Vulnérabilités (Tech)** | CERT-FR, CVE/NVD, CISA KEV, GitHub Advisories, Dependabot | Quotidienne | DevSecOps + RSSI | Qualification (CVSS+EPSS+expo) → ticket SLA |
| **Opportunités technologiques** | OWASP, éditeurs frameworks, blogs sécu | Mensuelle | Security Champions | Évaluation (ex. Passkeys, SAST, SBOM) → MAJ C7 |
| **Juridique & Réglementaire** | CNIL (RGPD), ANSSI (NIS2), EUR-Lex (CRA), LPM/DORA si applicable | Trimestrielle | DPO + RSSI | MAJ PSSI (C6) & plan conformité |

---

## 4. Analyse des compétences des équipes (C9)

*Croisement enquête + résultats d'audits + entretiens courts (Tech Leads, volontaires, besoins d'aménagements).*

| Groupe cible | Effectif | Profils | Constat (enquête + écarts audit) | Niveau actuel → Cible |
|---|---|---|---|---|
| **G1 — Socle** | `[N]` | `[Juniors / ...]` | `[...]` | `0–1 → 2` |
| **G2 — Pratique** | `[N]` | `[Confirmés / ...]` | `[...]` | `1–2 → 2+` |
| **G3 — Champions** | `[N]` | `[Leads volontaires]` | `[...]` | `2 → 3` |
| **G4 — DevSecOps** | `[N]` | `[Ops / Infra]` | `[...]` | `[...]` |
| **G5 — Pilotage** | `[N]` | `[PO / Managers]` | `[...]` | `0–1 → 2` |

---

## 5. Plan de formation & Ateliers Security by Design (C10)

### 5.1 Programme des modules et ateliers

| Module | Public | Format & Durée | Objectifs & Contenu pratique |
|---|---|---|---|
| **M1 — Culture cyber & PSSI** | Tous (G1–G5) | Plénière interactive (1 h 30) | Enjeux entreprise, retour sans blâme sur audits, PSSI (C6) |
| **M2 — Atelier *Attack & Fix* OWASP** | G1 + G2 | Lab pratique (Juice Shop + code maison) — 1 j | Exploiter puis corriger les failles trouvées en audit + C7 |
| **M3 — *Security by Design* & STRIDE** | G2 + G3 + G5 | Atelier collaboratif — 0,5 j | Threat modeling sur une vraie feature + *abuse cases* |
| **M4 — Revue de code & Secrets** | G1 + G2 + G3 | *Secure Code Review* collective — 3 h | Extraits anonymisés + pratique check-list PR |
| **M5 — Pipeline DevSecOps** | G4 + G3 | Atelier technique — 1 j | SAST/SCA/DAST en CI/CD, durcissement conteneurs |
| **M6 — *Security Champions*** | G3 | Coaching + temps dédié (0,5 j/sem) | Relais équipe, veille C8, animation CTF interne |

- **Pérennisation :** *Lunch & Learn* mensuels (30 min) + parcours d'**onboarding sécurité** obligatoire.

### 5.2 Mesure d'efficacité (Modèle de Kirkpatrick)
1. **Réaction :** questionnaire à chaud (> 4/5), taux de participation (> 90 %).
2. **Apprentissage :** quiz avant / après + validation des labs.
3. **Comportement :** taux d'utilisation check-list PR, baisse des alertes SAST/secrets en pre-commit.
4. **Résultats :** baisse des vulnérabilités critiques/hautes à l'audit suivant, respect des SLA de correction.

---

## 6. Adaptation au handicap selon le RGAA 4.1 (C11)

*En lien avec le référent handicap / RH — principes **POUR** (Perceptible, Utilisable, Compréhensible, Robuste).*

| Support / Situation | Adaptations RGAA 4.1 mises en œuvre |
|---|---|
| **Slides, PDF, Référentiel C7** | Contrastes ≥ 4,5:1 · **Jamais d'info uniquement par la couleur** (texte + icône) · Textes alternatifs (`alt`) sur tous les schémas · Titres structurés (`H1–H3`) · PDF balisés + version Markdown/HTML · **Jamais de code en capture d'écran** |
| **Sessions orales & Vidéos** | Sous-titres en direct + sous-titres synchronisés et **transcription textuelle** sur les replays · Description orale des éléments visuels |
| **Quiz & Plateforme LMS** | Navigation **100 % clavier** · Labels explicites · **Temps majoré / pas de chrono bloquant** |
| **Ateliers pratiques / Labs** | Alternatives CLI / texte brut · **Binômage (*pair programming*)** pour les outils graphiques complexes · Option distanciel / salle PMR |
| **Suivi** | Question besoins d'aménagements à l'inscription + item accessibilité dans l'évaluation à chaud |
