# Note de revision orale -- bloc-2

> A relire avant / pendant les 10 min devant le jury. Ce qui est sur la slide reste court ; ici : ce qu'il faut **dire**. 

- Candidat : **MASIA Antoine**
- Support : `MASIA-Antoine-soutenance-bloc-2.pptx`
- Nombre de slides : **9**

---


## Lexique des termes cles -- BC01

> Definis ces termes avec precision si le jury te les pose. Explique comme a un DSI.

---

### Certifications & normes

**CSPN -- Certification de Securite de Premier Niveau**
Certification delivree par l'**ANSSI** sur un **produit / systeme cible (la TOE)**. Elle atteste qu'un produit resiste a un attaquant de niveau modere apres ~25 jours-homme d'evaluation par un **CESTI** agree. Version francaise allegee des Criteres Communs (CC). != ISO 27001 qui certifie l'*organisation*.

**ISO 27001**
Norme internationale pour le **Systeme de Management de la Securite de l'Information (SMSI)**. Certifie que l'*organisation* gere ses risques SI de facon systematique (politiques, procedures, revues internes). != CSPN qui certifie le *produit ou SI cible*.

**ISO 27002**
Recueil de 93 mesures de securite applicatives et organisationnelles. Les articles ss.8.25-8.31 couvrent la securite dans le cycle de developpement logiciel (SDLC). Reference pour construire un plan d'action correctif.

**NIS2 (Directive 2022/2555)**
Directive europeenne elargie. Obligations de cybersecurite et de notification d'incidents (< 24 h) pour les entites essentielles (OES). Le Ministere de la Justice = entite essentielle. Transposee en droit francais en 2024.

---

### Evaluation & audit

**TOE -- Target of Evaluation**
Perimetre exact soumis a la CSPN. Ici : SI judiciaire (portail + app dossiers + API + BDD sensible). Tout ce qui est hors TOE n'est pas evalue -- il faut le delimiter precisement dans la cible de securite.

**CESTI -- Centre d'Evaluation de la Securite des Technologies de l'Information**
Laboratoire prive agree ANSSI qui realise l'evaluation technique (~25 j/h). Exemples : Quarkslab, AMOSSYS, Thales SIX GTS. Son rapport est soumis a l'ANSSI qui delivre (ou non) le certificat CSPN.

**PASSI -- Prestataire d'Audit de Securite des SI**
Label ANSSI pour les prestataires d'audit. Un audit a blanc PASSI *avant* le CESTI valide la cible de securite et reduit les risques d'echec couteux.

**Boite grise**
Methode d'audit intermediaire : l'auditeur dispose de comptes applicatifs et de documentation partielle (schemas, API spec) mais pas du code source complet. Adapte aux SI sensibles (donnees judiciaires) pour limiter les risques de DoS.

**CVSS -- Common Vulnerability Scoring System**
Score standardise (0-10) mesurant la severite d'une vulnerabilite.
- >= 9.0 : Critique (ex : SQLi public sans auth = 9.8)
- 7.0-8.9 : Eleve
- 4.0-6.9 : Moyen
Trois composantes : Base (exploitabilite / impact), Temporelle (patch dispo ?), Environnementale (contexte SI).

---

### Methode de risque EBIOS RM

**EBIOS Risk Manager**
Methode d'analyse de risques de l'ANSSI (version 2018). 5 ateliers structures :
1. Atelier 1 -- Cadrage & socle de securite (perimetre, biens, niveau socle 0-3)
2. Atelier 2 -- Sources de risque (SR) & objectifs vises (OV)
3. Atelier 3 -- Scenarios strategiques (impact sur les VM)
4. Atelier 4 -- Scenarios operationnels (chemins d'attaque EE, vraisemblance)
5. Atelier 5 -- Traitement du risque (plan d'action, risques residuels)

**Valeur Metier (VM) vs Bien Support (BS)**
VM = ce que l'organisation veut *vraiment* proteger : un processus metier ou une information critique. Ex : "dossiers judiciaires" (VM1). BS = l'actif technique qui *heberge* la VM (serveur BDD, API, reseau). La distinction est fondamentale dans EBIOS RM.

**DICT**
Criteres de securite francais :
- **D**isponibilite : le SI fonctionne quand on en a besoin
- **I**nteGrite : les donnees n'ont pas ete alterees
- **C**onfidentialite : seules les personnes autorisees y acCedent
- **T**racabilite : toute action est enregistree et verifiable
Remplace le triptyque CIA (Confidentiality / Integrity / Availability) pour les SI etatiques.

**Socle ANSSI**
Ensemble de mesures de base evaluees sur une echelle 0-3 (0 = absent, 3 = implemente et controle). Un score < 2/3 sur un item valide l'existence d'un scenario d'attaque dans EBIOS.

**SR / EE**
- SR (Source de Risque) : l'acteur malveillant (cybercriminel, insider, Etat)
- EE (Evenement Elementaire) : chaque etape du chemin d'attaque
  EE.1 Connaitre -> EE.2 Rentrer -> EE.3 Trouver -> EE.4 Exploiter

---

### Vulnerabilites (OWASP Top 10:2025)

**SQLi -- Injection SQL (OWASP A05:2025 / CWE-89)**
L'attaquant insere du code SQL dans un champ de saisie. Si l'application concatene directement la saisie dans la requete (au lieu de requetes preparees), le moteur BDD execute le code malveillant.
Impact : lecture, modification, suppression de tables entieres. CVSS jusqu'a 9.8.
Remede : requetes preparees (PDO/ORM) + compte BDD en moindre privilege (SELECT/INSERT uniquement, 0 SUPERUSER).

**XSS -- Cross-Site Scripting (OWASP A05:2025 / CWE-79)**
Injection de code JavaScript malveillant dans une page web.
- XSS stocke : payload enregistre en BDD, execute pour chaque visiteur
- XSS reflechi : via un lien piege
Impact : vol de cookies de session, redirection, defacement.
Remede : echappement des sorties (htmlspecialchars), Content Security Policy (CSP), HttpOnly sur cookies.

**CSRF -- Cross-Site Request Forgery (OWASP A01:2025 / CWE-352)**
Forcer le navigateur d'un utilisateur authentifie a envoyer une requete non desiree (ex : modifier un dossier judiciaire depuis un site tiers). Exploite la confiance du serveur envers le navigateur.
Remede : jeton CSRF (synchronizer token pattern), SameSite=Strict sur les cookies.

**API sans authentification (OWASP A07:2025 / CWE-287)**
Endpoint API accessible sans credential valide. Permet l'acces direct aux donnees sans passer par le portail securise.
Impact : exfiltration de donnees judiciaires sans trace ni alerte. CVSS jusqu'a 9.1.
Remede : authentification JWT (JSON Web Token), API Gateway avec validation systematique, OAuth2.

---

### Outils d'audit

- **Burp Suite / OWASP ZAP** (couche Web/API) : proxy HTTP pour intercepter et modifier les requetes. Detection SQLi, XSS, CSRF, fuzzing.
- **Nessus / OpenVAS** (couche infra/reseau) : scanner CVE, mauvaises configurations, patchs manquants.
- **Semgrep** (SAST -- Static Application Security Testing) : analyse statique du code source. Detecte les patterns dangereux (concatenation SQL, entrees non validees) directement dans le code.
- **Trivy** (SCA -- Software Composition Analysis) : vulnerabilites dans images Docker et dependances (CVE dans librairies tierces).
- **SIEM** (Security Information and Event Management) : agregat et correlation des logs pour detecter les incidents en temps reel.

---

### References

- **OWASP ASVS** : Application Security Verification Standard. 3 niveaux (L1 opportuniste / L2 standard / L3 critique). Criteres verifiables pour l'audit applicatif.
- **RBAC** (Role-Based Access Control) : gestion des droits par roles (admin, juge, avocat) au lieu de par individu. Limite l'impact d'une compromission.
- **DMZ** (DeMilitarized Zone) : segment reseau protege par deux pare-feu, entre Internet et le reseau interne. Les serveurs exposes (portail web, SMTP, DNS) sont en DMZ. Le reseau interne (BDD sensible, messagerie) est derriere le second pare-feu.

---


---

## Notes orales -- slide par slide

---

## Slide 1 -- Sécuriser les développements & former au Security by Design

*Fichier source :* `01-titre.md`

### A mentionner a l'oral

- Te présenter en consultant : objectif = ancrer la sécurité dans le développement et la formation.
- Rappeler les 3 entrées du sujet : enquête, cartographie, résultats d’audits.
- Annoncer le fil C6→C11 (politique → référentiel → veille → compétences → formation → RGAA).

---

## Slide 2 -- Diagnostic des 3 données d’entrée

*Fichier source :* `02-diagnostic-entrees.md`

**Message cle (footer) :** Message clé : partir des 3 entrées du sujet, pas d’une PSSI générique.

### A mentionner a l'oral

- Synthétiser en 30–40 s les 3 entrées : ce sont tes preuves, pas des opinions.
- Montrer l’écart déclaratif vs audit (ex. « on maîtrise SQLi » alors qu’une faille est trouvée).
- Mentionner tôt les besoins handicap → tu prépareras C11 (souvent oublié).

### Rappels affiches sur la slide

- Cartographie : applications N1 / N2 / N3 + stacks réelles
- Audits : top failles récurrentes + ce qui est déjà en place
- Enquête : niveaux déclarés, écarts vs audits, volontaires Champions
- Besoins d’aménagement signalés (lien C11)

---

## Slide 3 -- Politique de sécurité applicative  ·  C6

*Fichier source :* `03-politique-c6.md`

**Message cle (footer) :** Message clé : politique proportionnée à la criticité, sponsorisée par la direction.

### A mentionner a l'oral

- Insister : co-construction avec les acteurs, sinon PDF mort.
- Exigences proportionnées N1/N2/N3 issues de la cartographie.
- Citer les SLA et le processus de dérogation (durée limitée + mesure compensatoire).
- PDCA / SAMM = pilotage, pas one-shot.

### Rappels affiches sur la slide

- Acteurs : Direction, RSSI, DSI/CTO, Devs/Ops, DPO, Métiers, RH
- Règles par criticité N1/N2/N3 (Security by Design, Go/No-Go MEP)
- SLA vulnérabilités : Critique < 48 h · Élevée < 7 j · Moyenne < 30 j
- Dérogations formalisées + revue annuelle PDCA / OWASP SAMM

---

## Slide 4 -- Référentiel « Développeur Sécurité »  ·  C7

*Fichier source :* `04-referentiel-c7.md`

**Message cle (footer) :** Message clé : règles concrètes sur les vraies stacks + exemples ❌/✅.

### A mentionner a l'oral

- Security by Design = shift left ; Privacy by Design = RGPD art. 25.
- Donner 1 exemple ❌/✅ adapté à la stack réelle du sujet.
- Expliquer SAST vs SCA vs DAST et où ça se place dans la CI.
- Progressive security gates : warning d’abord, puis blocage Critique/Haute.

### Rappels affiches sur la slide

- Principes Security by Design & Privacy by Design (RGPD art. 25)
- Règles ciblées : SQLi, IDOR, secrets, auth — stacks de la cartographie
- Protocoles : check-list PR + SAST / SCA / DAST en CI (security gates)
- Format vivant : wiki Git, adoptable au quotidien

---

## Slide 5 -- Dispositif de veille (3 axes)  ·  C8

*Fichier source :* `05-veille-c8.md`

**Message cle (footer) :** Message clé : 3 axes + filtre SBOM/cartographie + action traçable.

### A mentionner a l'oral

- Ne pas oublier le 3ᵉ axe : **opportunités technologiques** (exigence C8).
- Filtrer par cartographie / SBOM (sinon noyade CVE).
- Citer CRA si éditeur logiciel + RGPD/NIS2 selon le contexte.
- Toute veille doit finir en ticket ou MAJ C6/C7.

### Rappels affiches sur la slide

- Technique : CERT-FR, CVE/NVD, CISA KEV, EPSS, Dependabot
- Juridique : RGPD, NIS2, CRA, LPM (selon secteur)
- Opportunités technologiques : Passkeys, SAST, SBOM…
- Circuit : collecte → filtrage → qualification → ticket → diffusion

---

## Slide 6 -- Analyse des compétences  ·  C9

*Fichier source :* `06-competences-c9.md`

**Message cle (footer) :** Message clé : croiser enquête déclarative et constats d’audit.

### A mentionner a l'oral

- Expliquer l’échelle 0–3 et comment tu as groupé (G1–G5).
- Valoriser le croisement enquête × audits (biais d’auto-évaluation).
- Identifier les futurs Security Champions dès maintenant.
- Lier aux besoins d’aménagement pour C11.

### Rappels affiches sur la slide

- Matrice 0–3 (non initié → référent)
- Groupes G1→G5 selon niveaux et métiers
- Écarts déclaratif vs audits (ex. SQLi « maîtrisée » mais trouvée en prod)
- Volontaires Security Champions + besoins d’aménagements

---

## Slide 7 -- Plan de formation & ateliers  ·  C10

*Fichier source :* `07-formation-c10.md`

**Message cle (footer) :** Message clé : ateliers pratiques Attack & Fix, pas des slides de 3 heures.

### A mentionner a l'oral

- Différencier les publics (reco ANSSI) : pas de formation unique.
- Insister sur le pratique (Attack & Fix, Juice Shop / code maison).
- Security Champions = temps dédié officiel, sinon ça meurt.
- Kirkpatrick 1→4 : satisfaction → acquis → comportement → résultats métier.

### Rappels affiches sur la slide

- Parcours différenciés par public (juniors, confirmés, leads, Ops, managers)
- Ateliers : Attack & Fix, STRIDE / Security by Design, Secure Code Review
- Pérennisation : Security Champions (temps dédié), Lunch & Learn, onboarding
- Mesure Kirkpatrick (4 niveaux) + KPI (baisse des failles critiques)

---

## Slide 8 -- Accessibilité & handicap (RGAA)  ·  C11

*Fichier source :* `08-rgaa-c11.md`

**Message cle (footer) :** Message clé : RGAA 4.1 (POUR) — jamais de code en image, jamais uniquement la couleur.

### A mentionner a l'oral

- Ne jamais zapper C11 : compétence explicite BC02, très rentable devant le jury.
- Citer RGAA 4.1 + POUR + 2–3 mesures concrètes sur tes supports/labs.
- Lier aux besoins recensés dans l’enquête / avec le référent handicap.
- Phrase utile : l’accessibilité aide aussi toute l’équipe (clarté des supports).

### Rappels affiches sur la slide

- RGAA 4.1 — principes POUR (Perceptible, Utilisable, Compréhensible, Robuste)
- Supports : contrastes ≥ 4,5:1, alt, PDF balisés, code en texte brut
- Vidéos : sous-titres + transcriptions ; labs : clavier / binômage / temps majoré
- Coordination référent handicap / RH dès l’inscription

---

## Slide 9 -- Conclusion & prochaines étapes

*Fichier source :* `09-conclusion.md`

**Message cle (footer) :** Posture : consultant — culture Shift Left, conformité durable.

### A mentionner a l'oral

- Terminer sur le ROI et 2–3 priorités immédiates actionnables.
- Rappeler le lien BC01→BC02 : diagnostiquer/corriger puis pérenniser.
- Posture consultant : décisions demandées (validation politique, budget formation).

### Rappels affiches sur la slide

- Synthèse ROI : baisse des vulnérabilités, culture sécurité, conformité
- Priorités immédiates : publier C6/C7, lancer le parcours G1–G3, activer la veille

---
