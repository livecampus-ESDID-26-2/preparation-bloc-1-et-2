# Fiche C7 — Mettre en place un référentiel « Développeur Sécurité »

> **Compétence officielle (RNCP37173BC02) :** *« Mettre en place un référentiel "développeur sécurité" à destination des développeurs, en définissant des protocoles de développement et de tests issus du Security by Design, afin d'élaborer des bonnes pratiques par l'utilisation des outils (framework, composants…) les plus pertinents. »*
>
> **Sources de cours & projets :** `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (MVC, PDO, entités immutables, sessions, auth), pratiques Symfony (framework sécurisé, Twig/CSRF/Doctrine), `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Bandit, Trivy, CI GitHub Actions), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ B Revue de code, § C Tests de sécurité), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 4) & `5`, `09-banque-references.md` (OWASP Top 10).

---

## 1. Les principes du *Security by Design*

Intégrer la sécurité **dès la conception** (*Shift Left*) plutôt qu'en fin de projet : corriger une faille en conception coûte 10 à 100 fois moins cher qu'en production.

- **Sécurité par défaut** : tout est fermé par défaut (liste blanche plutôt que liste noire).
- **Moindre privilège** : chaque utilisateur, service ou compte BDD n'a que les droits strictement nécessaires.
- **Défense en profondeur** : plusieurs barrières indépendantes (ex. validation front + validation back + requêtes préparées + compte BDD restreint).
- **Ne jamais faire confiance aux entrées** (*Zero Trust* sur les entrées) : valider, typer, échapper toute donnée entrante (formulaire, URL, header, cookie, API tierce).
- **Échec sécurisé (*Fail Secure*)** : en cas d'erreur, refuser l'accès et ne pas afficher de stack trace à l'utilisateur.
- **Réduction de la surface d'attaque** : désactiver les fonctions, endpoints et dépendances inutiles.
- **Privacy by Design** (RGPD, art. 25) : minimisation des données collectées, pseudonymisation/chiffrement, durée de conservation.

---

## 2. Le cycle de développement sécurisé (S-SDLC)

| Phase | Pratiques du référentiel | Outils / Standards |
|---|---|---|
| **1. Exigences** | User stories de sécurité, *abuse cases*, niveau d'exigence selon criticité | **OWASP ASVS** (L1/L2/L3) |
| **2. Conception** | **Threat modeling** (**STRIDE** : Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege), revue d'architecture | OWASP Threat Dragon |
| **3. Codage** | Règles de codage par techno, frameworks sûrs, zéro secret en dur, linters et hooks *pre-commit* | **OWASP Cheat Sheets**, Gitleaks / TruffleHog, ESLint / PHPStan |
| **4. Vérification** | **Revue de code obligatoire** (Peer Review + check-list sécu), tests unitaires sécurité, **SAST + SCA + DAST** | **Bandit**, **SonarQube**, **Semgrep** (SAST) · **Trivy**, Dependabot (SCA) · **OWASP ZAP**, **Burp Suite** (DAST) |
| **5. Déploiement** | Pipeline **CI/CD avec *security gates*** bloquantes, images Docker durcies/minimales, IaC vérifiée | GitHub Actions / GitLab CI, Trivy |
| **6. Maintenance** | **SBOM**, gestion des vulnérabilités, montées de version automatisées, veille CVE | Dependabot / Renovate, CERT-FR |

---

## 3. Choix des frameworks et composants sécurisés (exemples concrets de mes projets)

Un bon référentiel guide les développeurs vers des **frameworks qui sécurisent par défaut** :
- **PHP / Symfony** (pratiques Symfony, `12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) :
  - **SQLi** : ORM Doctrine ou **PDO avec requêtes préparées** obligatoires ;
  - **XSS** : échappement automatique par le moteur de templates (**Twig**) + en-tête `Content-Security-Policy` ;
  - **CSRF** : jetons anti-CSRF natifs sur tous les formulaires modifiant l'état ;
  - **Authentification & sessions** : hachage moderne (**Argon2id / bcrypt**), cookies `HttpOnly`, `Secure`, `SameSite`, régénération d'ID de session ;
  - **Contrôle d'accès** : RBAC / Voters côté serveur sur chaque route (jamais uniquement côté front) ;
  - **Architecture propre** : MVC + objets métier immutables (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`).
- **Critères de sélection d'une librairie tierce** : activement maintenue, absence de CVE critique ouverte, licence compatible, provenance vérifiée, inventoriée dans un **SBOM**.

---

## 4. Protocoles de développement et de tests (concret)

### Protocole de Pull Request / Revue de code (`Stratégie-SI ch.7 § B`)
1. Aucun `push` direct sur `main` ; branche dédiée + Pull Request obligatoire.
2. **Check-list sécurité PR** vérifiée par l'auteur et le relecteur (au moins 1 pair, ou un *Security Champion* pour les modules sensibles) :
   - [ ] Entrées validées côté serveur ?
   - [ ] Requêtes paramétrées (pas de concaténation SQL/OS) ?
   - [ ] Contrôle d'accès vérifié sur l'objet (anti-IDOR) ?
   - [ ] Aucun secret / clé API / mot de passe dans le diff ?
   - [ ] Erreurs gérées proprement sans fuite technique ?
   - [ ] Nouvelles dépendances vérifiées ?

### Protocole de tests automatisés en CI/CD (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`)

| Moment | Contrôle | Règle de blocage (*Security Gate*) |
|---|---|---|
| **Pre-commit (local)** | Scan de secrets (Gitleaks) + linter | Bloquant si secret détecté |
| **À chaque Pull Request** | **SAST** (Semgrep / Bandit / SonarQube) + **SCA** (Trivy / `npm audit` / `composer audit`) | **Bloquant** sur toute faille Critique ou Haute (sauf faux positif documenté et validé) |
| **Sur préproduction (nightly / release)** | **DAST** (OWASP ZAP) + scan image Docker (Trivy) | Bloquant avant mise en production si Critique/Haute |
| **Annuel / release majeure** | Test d'intrusion manuel (Burp Suite / PASSI) | Plan de remédiation validé avant/après MEP |

---

## 5. Format et adoption du référentiel

Pour qu'il soit réellement lu par les développeurs (et pas oublié dans un PDF de 200 pages) :
- Format **vivant** (wiki interne / dépôt Git versionné) ;
- Organisé **par stack de la cartographie applicative** (PHP/Symfony, JS/Node, Python, Docker…) ;
- Construit avec des exemples courts **« Mauvais code ❌ / Bon code ✅ »** issus des vrais audits de l'entreprise ;
- Relié directement au **modèle de Pull Request** et mis à jour par la **veille (C8)**.
