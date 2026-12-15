# Notes de révision orale — BC02 SecureDev

> Candidat : **MASIA Antoine** · Support : `MASIA-Antoine-soutenance-bloc-2.pptx`  
> Oral **20 min** · 37 slides · Compétences **C6 → C11**

---

## Partie A — Fil à retenir (30 s)

SecureDev a 50 développeurs (15 / 25 / 10), 3 apps critiques (A portail, B API, C projets) et 4 failles d’audit (SQLi Critique, MFA Élevée, droits Moyenne, pas de tests auto Moyenne).  
Ma réponse : **politique (C6) + référentiel (C7) + correctifs + CI/CD + veille (C8) + formation différenciée (C9/C10) + RGAA (C11)**.

---

## Partie B — Slide par slide

### Slide 1 — Titre
Consultant SecureDev. Fil : diagnostic → objectifs → référentiel → failles → auto → veille → compétences → planning → RGAA.

### Slide 2 — Diagnostic
Preuves = 3 annexes. Lier A↔MFA/validation, B↔SQLi/accès, C↔tests auto. Lacune enquête = automatisation.

### Slide 3 — Flux entre les applications
Schéma annexe 3 : A ↔ API B (données clients, contrôle d'accès + validation) · C ↔ API B (données de projet, accès sécurisé + surveillance continue). L'API B est le point central → priorité de la remédiation.

### Slide 4 — Objectifs / politique (C6)
Objectifs CID sur données clients & API. Acteurs Direction/RSSI/CTO/Devs/PO/RH. Délais de correction 2 jours / 1 semaine / 1 mois / 3 mois (critique / élevée / moyenne / faible = les 4 niveaux de l'audit, = SLA). Exceptions 1 mois max avec protection temporaire. Revue annuelle (= PDCA, maturité SAMM). S'appuie sur l'existant (processus de dév/MEP, SonarQube, audit).

Rôles des acteurs :
- **Direction** : valide la politique, donne le budget et le temps de formation.
- **RSSI** : écrit et fait appliquer la politique, signe les exceptions, suit les indicateurs.
- **CTO** : choisit les outils et fait intégrer les contrôles dans le pipeline.
- **Lead Devs** : appliquent le référentiel dans leur équipe, font les revues de code, décident du Go / No-Go avec les Champions.
- **PO** : ajoute les exigences de sécurité dans les user stories et priorise les corrections dans le backlog.
- **RH** : organisent les formations et l'onboarding, avec le référent handicap.

### Slide 5 — Référentiel (C7)
6 familles : injections, accès serveur, auth/MFA, secrets, erreurs/logs, composants (frameworks/ORM maintenus, libs validées, IdP). Source de vérité = wiki Git.

### Slides 6 à 11 — Les 6 règles du référentiel (détail)
Même format partout : faille ou app SecureDev concernée · outil qui vérifie · tableau Interdit / Obligatoire.
- **6 Injections** : requête préparée / ORM, validation serveur, échappement. SQLi API B + App A. A05:2025.
- **7 Contrôle d'accès** : vérif serveur à chaque appel, anti-IDOR, RBAC + refus par défaut. API B. A01:2025.
- **8 Auth & sessions** : MFA via IdP, Argon2id/bcrypt, cookie HttpOnly/Secure/SameSite. MFA admin absent. A07:2025.
- **9 Secrets** : coffre / secrets CI, un secret par environnement, Gitleaks. Règle préventive (l'audit ne cite pas de fuite). **Jamais de secret, de .env ni de données clients envoyés à un assistant IA** : fichiers sensibles exclus (.cursorignore, exclusions Copilot), données fictives, outils IA validés uniquement.
- **10 Erreurs & logs** : message générique, logs sécu sans données sensibles, échec sécurisé. Surveillance C ↔ B. A09 / A10:2025.
- **11 Composants** : frameworks/IdP éprouvés, vérif avant ajout, SCA + Trivy + SBOM. A03:2025. Code proposé par une IA = relu et testé comme tout code ; paquet suggéré par l'IA vérifié avant l'ajout (slopsquatting).

### Slide 12 — Remédiation
Lire chaque ligne : faille → où + délai → correctif → règle qui l'empêche de revenir → test qui le vérifie.

| Faille | Où · délai | Correctif | Règle | Test auto |
|---|---|---|---|---|
| SQLi API (Critique) | API B + App A · 48 h | Requêtes préparées + validation serveur | Injections (6) | SAST + DAST ZAP |
| MFA admin (Élevée) | App A + consoles · 7 j | MFA via l'IdP | Auth (8) | DAST connexion admin |
| Droits larges (Moyenne) | API B · 1 mois | RBAC + contrôle du propriétaire | Accès (7) | Tests d'autorisation CI |
| Pas de tests auto (Moyenne) | App C puis toutes · 1 mois | Pipeline avec gates bloquantes | Secrets, erreurs, composants (9–11) | Gitleaks, SAST, SCA, DAST (13) |

### Slide 13 — Automatisation (synthèse)
Pre-commit Gitleaks → PR SAST/SCA/SonarQube → préprod ZAP → Trivy/SBOM → Go/No-Go Critique/Haute → prod : surveillance continue de l'API B.

### Slides 14 à 19 — Les 6 étapes du pipeline (détail)
Même format : c'est quoi · outils · ce que ça détecte · si ça échoue · lien SecureDev.
- **14 Local (pre-commit)** : Gitleaks + linters à chaque commit ; commit refusé si secret. Contournable → la CI refait le scan.
- **15 Pull Request** : SAST (code, Semgrep/SonarQube) + SCA (dépendances) + 1 relecteur avec check-list ; fusion bloquée si Critique/Haute. SonarQube déjà connu des intermédiaires.
- **16 Build** : Trivy sur l'image + SBOM archivé ; image non publiée si échec. Hypothèse conteneurs à annoncer.
- **17 Préprod (DAST)** : OWASP ZAP sur l'app qui tourne, données fictives ; pas de MEP si échec. SAST lit le code, DAST teste l'app.
- **18 Go / No-Go** : 0 Critique/Haute ouverte ; exception RSSI 1 mois max ; décision Tech Lead + Champion.
- **19 Production** : logs + alertes (API B), revue des accès, veille → ticket, retour d'expérience → nouvelle règle/test.

### Slide 20 — Veille (C8, synthèse)
Tech quotidien (CERT-FR, KEV) · Juridique trimestriel · Opportunités mensuel. Filtré A/B/C. Alerte → ticket avec délai de correction.

### Slides 21 à 25 — La veille en détail (C8)
- **21 Tech** : CERT-FR, NVD/CVE, CISA KEV (failles déjà exploitées), avis frameworks ; quotidien ; DevSecOps + RSSI.
- **22 Juridique** : RGPD/CNIL (72 h), NIS2 (selon taille/secteur, à vérifier), CRA (signalement depuis sept. 2026, complet fin 2027) ; trimestriel ; DPO + RSSI.
- **23 Opportunités** : OWASP, éditeurs, conférences ; passkeys, règles SAST, signature d'images ; mensuel ; Security Champions ; pilote avant adoption.
- **24 Filtre** : comparer l'alerte au SBOM ; priorité CVSS + KEV + exposition (A et B avant C).
- **25 Sortie** : alerte → gravité → ticket → correction → vérif pipeline ; délais de la politique ; tableau de bord mensuel.

### Slide 26 — Compétences (C9, synthèse)
4 sources pour le vrai niveau → 3 niveaux = 3 parcours.

### Slides 27 à 30 — Compétences en détail (C9)
- **27 Méthode** : questionnaire (déclaratif) → entretiens 20 min avec les chefs d'équipe → lien avec les failles de l'audit → exercice pratique SQLi dans un lab. Un dev peut changer de groupe.
- **28 Débutants (15)** : bases, pas de Security by Design ni d'outils. Risque = SQLi. Socle OWASP + 6 règles. Objectif : quiz + corriger seul une SQLi (requête préparée).
- **29 Intermédiaires (25)** : concepts + SonarQube basique, **pas de tests auto** (faille 4). Revue de code + SAST/SCA/DAST. Objectif : test bloquant dans le pipeline de l'app C. Groupe prioritaire.
- **30 Avancés (10)** : standards + politiques déjà mises en place. Security Champions, STRIDE + animation des revues. Condition : ~10 % de temps dédié officiel.

### Slide 31 — Planning des ateliers (C10)
M1 socle OWASP (débutants) + Attack & Fix SQLi (tous) · M2 MFA/accès (intermédiaires) · M2–3 DevSecOps (intermédiaires + avancés) · M3 STRIDE + revue de code (avancés).

### Slides 32 et 33 — Organisation et mesure (C10)
- **32 Organisation** : ateliers 3 h, 12 max, 70 % pratique · **Lunch & Learn** = 1 h par mois au déjeuner, un Champion présente une faille ou un outil (entretient les acquis) · **Onboarding** = socle sécurité pour chaque nouvel arrivant avant de coder · animé par les Champions.
- **33 Kirkpatrick** : 1 satisfaction (questionnaire fin d'atelier) → 2 apprentissage (quiz avant/après) → 3 comportement (pull requests conformes au référentiel) → 4 résultats (moins de failles : pipeline, prod, audit).

### Slides 34 et 35 — Accessibilité RGAA (C11)
- **34 RGAA** = référentiel français pour rendre un contenu numérique utilisable par les personnes handicapées ; reprend la norme internationale WCAG niveau AA. **POUR** : Perceptible (voir ou entendre : alt, sous-titres) · Utilisable (sans souris : lab au clavier) · Compréhensible (clair, même déroulé) · Robuste (marche avec le lecteur d'écran : PDF balisé, code en texte).
- **35 Mesures** : avant = demander les besoins à l'inscription + référent handicap ; après = vérifier (WAVE, Axe, PowerPoint) + avis. Contraste 4,5:1 → malvoyants · alt → aveugles · PDF balisé → aveugles · sous-titres + transcription → sourds · clavier → handicap moteur · binômage → dys, attention · temps majoré → dys, moteur.

### Slide 36 — Coût de la formation vs coût d'une faille
- **Formation ≈ 42 250 €** pour 50 personnes : temps des devs 22 750 € (455 h × 50 €/h) + formateur 10 500 € (14 ateliers × 750 €) + supports, labs, accessibilité 9 000 €.
- **Par personne** : débutant 740 € (7 h) · intermédiaire 890 € (10 h) · avancé 890 € (10 h) · moyenne 845 €.
- **1 fuite de données (SQLi API B) ≈ 390 000 €** : perte de clients 200 k€ + amende CNIL 100 k€ + arrêt/correction 40 k€ + réponse à incident 30 k€ + juridique 20 k€.
- **≈ 9 fois plus cher**. Plafond RGPD défaut de sécurité : 10 M€ ou 2 % du CA mondial. Ordres de grandeur, CA de SecureDev inconnu.

### Slide 37 — Conclusion
- **Tout de suite** : corriger les SQLi de l'API B + MFA admin → mesure : 0 SQLi au nouveau test, 100 % des admins avec MFA.
- **Sous 90 jours** : publier le référentiel, tests bloquants dans le pipeline (« gates »), 1er cycle d'ateliers → mesure : tous les projets passent par les tests, satisfaction ≥ 4/5.
- **Sous 6 mois** : 1 Champion actif par équipe, maturité mesurée avec OWASP SAMM (note de 0 à 3) → mesure : moins de failles critiques/élevées, délais de correction respectés (2 j / 1 sem. / 1 mois), 90 % des pull requests relues avec la checklist sécurité.

---

## Partie C — Lexique BC02 (jury)

**Security by Design** — intégrer la sécurité dès la conception (threat modeling, règles de code), pas en fin de projet.

**OWASP SAMM** — modèle de maturité pour piloter la sécu logicielle (évaluation + feuille de route).

**SAST / SCA / DAST** — analyse code source / dépendances / application en exécution.

**SBOM** — inventaire des composants logiciels (utile veille CVE + CRA).

**Security Champion** — dev référent sécu dans une équipe, avec temps dédié.

**Kirkpatrick** — 4 niveaux d’évaluation formation : satisfaction → acquis → comportement → résultats.

**RGAA 4.1** — référentiel FR d’accessibilité (WCAG 2.1 AA) ; 4 principes POUR.

**IDOR** — accès à une ressource d’un autre utilisateur en changeant un identifiant ; se corrige côté serveur.

**RBAC** — contrôle d’accès basé sur les rôles.

**PDCA** — Plan Do Check Act : amélioration continue de la politique.

---

## Partie D — Sources utiles

| Source | Usage |
|---|---|
| OWASP Top 10:2025 | Cartographier SQLi / auth / accès |
| OWASP ASVS | Exigences vérifiables pour le référentiel |
| OWASP SAMM | Maturité C6 |
| Guide hygiène ANSSI | Socle organisationnel |
| RGAA 4.1 (accessibilite.numerique.gouv.fr) | C11 |
| CERT-FR / CISA KEV | Veille C8 |
