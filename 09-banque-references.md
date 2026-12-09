# Banque de références exactes & Extraits prêts à copier

> **Objectif :** tout ce qu'il faut citer **sans erreur** le jour J (codes OWASP, articles de loi, délais légaux, mesures ISO/ANSSI, matrices et exemples *Mauvais code ❌ / Bon code ✅*).

---

## 1. OWASP Top 10 (2021) — Catalogue prêt à piocher

| Code | Risque OWASP | CWE clés | Contre-mesure principale (*Security by Design*) | Détection |
|---|---|---|---|---|
| **A01** | **Broken Access Control** *(IDOR, élévation)* | CWE-200, CWE-639 | Contrôle d'accès côté serveur sur **chaque objet** (RBAC / Voters), refus par défaut | Burp Suite, ZAP, revue manuelle |
| **A02** | **Cryptographic Failures** | CWE-319, CWE-327 | TLS 1.3, chiffrement au repos, **Argon2id / bcrypt** (jamais MD5/SHA1), secrets hors code | Semgrep, Gitleaks, Nessus |
| **A03** | **Injection** *(SQLi, XSS, OS)* | CWE-89, CWE-79, CWE-78 | Requêtes préparées (**PDO / Doctrine**), échappement contextuel (**Twig**), CSP | Semgrep, Bandit, Burp, ZAP |
| **A04** | **Insecure Design** | CWE-209, CWE-256 | **Threat modeling (STRIDE)**, *abuse cases*, OWASP ASVS dès la conception | Revue d'architecture |
| **A05** | **Security Misconfiguration** | CWE-16 | Durcissement, en-têtes HTTP (`CSP`, `HSTS`, `X-Content-Type-Options`), désactiver debug/comptes défaut | Nessus, Trivy, ZAP |
| **A06** | **Vulnerable & Outdated Components** | CWE-1104 | Inventaire **SBOM**, mises à jour régulières (MCO), scan dépendances CI | **Trivy**, Dependabot, `composer/npm audit` |
| **A07** | **Identification & Auth Failures** | CWE-287, CWE-384 | **MFA**, politique mots de passe ANSSI, cookies `HttpOnly; Secure; SameSite`, anti brute-force | Burp Suite, revue config |
| **A08** | **Software & Data Integrity Failures** | CWE-502, CWE-829 | Signature des artefacts/images, CI/CD sécurisée, pas de désérialisation non fiable | Revue CI/CD, Trivy |
| **A09** | **Security Logging & Monitoring Failures** | CWE-778 | Journaliser auth, échecs, accès sensibles, centraliser hors serveur (SIEM), alerter | Audit logs / monitoring |
| **A10** | **Server-Side Request Forgery (SSRF)** | CWE-918 | Liste blanche d'URL/domaines autorisés, bloquer les IP internes (`169.254.169.254` cloud) | Burp Suite, revue de code |

---

## 2. Cadre légal & réglementaire — Articles et délais exacts

| Texte | Champ d'application | Points / Articles clés à citer | Sanctions / Délais |
|---|---|---|---|
| **RGPD** (UE 2016/679) | Tout traitement de données personnelles (UE) | **Art. 9** (données sensibles/santé) · **Art. 25** (*Privacy by Design & by Default*) · **Art. 32** (sécurité des traitements) · **Art. 33** (notification CNIL) | Notification CNIL **< 72 h** · Jusqu'à **20 M€ ou 4 % du CA mondial** |
| **Directive NIS2** (UE 2022/2555) | Entités Essentielles (EE) et Importantes (EI) | Gestion des risques, sécurité de la chaîne d'approvisionnement, formation dirigeants | Alerte précoce **24 h** · Notification **72 h** · Rapport final **1 mois** |
| **Cyber Resilience Act (CRA)** | Produits comportant des éléments numériques (logiciels, SaaS/IoT) | *Security by Design*, **SBOM**, gestion des vulnérabilités sur tout le cycle de vie | Signalement failles exploitées **24 h** (dès sept. 2026 ; application complète fin 2027) |
| **LPM** (Code de la défense) | Opérateurs d'Importance Vitale (OIV) | Règles strictes ANSSI, homologation, audits par prestataires qualifiés **PASSI** | Contrôle ANSSI |
| **Code pénal (STAD)** | Toute atteinte à un système informatique | **Art. 323-1** (accès/maintien frauduleux) · **Art. 323-2** (entrave) · **Art. 323-3** (modification/extraction) | D'où l'obligation absolue d'une **convention d'audit signée** avant tout test |
| **Loi 2005 / RGAA 4.1** | Accessibilité numérique (public + entreprises > 250 M€ CA + inclusion RH) | **Art. 47** · **RGAA 4.1** (106 critères, WCAG 2.1 AA, principes **POUR**) | Obligation d'aménagement raisonnable des formations internes |

---

## 3. Mesures clés ISO/IEC 27002:2022 (Développement sécurisé) & ANSSI

### ISO/IEC 27002:2022 — Clauses applicatives (très appréciées du jury)
- **8.25** : Cycle de vie de développement sécurisé (S-SDLC)
- **8.26** : Exigences de sécurité des applications
- **8.27** : Principes d'architecture et d'ingénierie des systèmes sécurisés (*Security by Design*)
- **8.28** : Codage sécurisé
- **8.29** : Tests de sécurité dans les phases de développement et d'acceptation
- **8.30** : Développement externalisé (clauses sous-traitants)
- **8.31** : Séparation des environnements de développement, de test et de production
- **8.15** : Journalisation · **8.8** : Gestion des vulnérabilités techniques

### Principes & Guides ANSSI incontournables (`Méthodologie-Audit ch.4`)
- **4 principes :** Moindre privilège · Défense en profondeur · Séparation des responsabilités · Traçabilité.
- **Guides clés :** *Guide d'hygiène informatique* (42 mesures), *Recommandations relatives à l'authentification multifacteur et aux mots de passe*, *Guide d'élaboration d'une PSSI*, *Recommandations pour l'administration sécurisée des SI*, *EBIOS Risk Manager*, *Référentiel PASSI*, *Guide CSPN*.

---

## 4. Matrice de priorisation & SLA prêts à coller

| Gravité / Exposition | Exposé Internet | Interne uniquement |
|---|---|---|
| **Critique (CVSS 9–10) ou Exploit connu (KEV)** | **P1 — < 48 h** | **P2 — < 7 jours** |
| **Élevée (CVSS 7–8.9)** | **P2 — < 7 jours** | **P3 — < 30 jours** |
| **Moyenne (CVSS 4–6.9)** | **P3 — < 30 jours** | **P4 — < 90 jours** |
| **Faible (CVSS < 4)** | **P4 — < 90 jours** | Backlog / accepté |

---

## 5. Extraits « Mauvais code ❌ / Bon code ✅ » (pour C7 & C10)

### 1) Injection SQL — PHP / PDO (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`)
```php
// ❌ MAUVAIS : concaténation directe → vulnérable SQLi (ex: admin' --)
$stmt = $pdo->query("SELECT * FROM users WHERE email = '" . $_POST['email'] . "'");

// ✅ BON : requête préparée paramétrée
$stmt = $pdo->prepare("SELECT * FROM users WHERE email = :email");
$stmt->execute(['email' => $_POST['email']]);
```

### 2) Contrôle d'accès / IDOR — Symfony (pratiques Symfony)
```php
// ❌ MAUVAIS : vérifie seulement que l'utilisateur est connecté
#[IsGranted('ROLE_USER')]
public function show(Record $record): Response { ... }

// ✅ BON : Voter qui vérifie l'appartenance de l'objet à l'utilisateur/clinique
#[IsGranted('RECORD_VIEW', subject: 'record')]
public function show(Record $record): Response { ... }
```

### 3) XSS — Templates Twig / React
```twig
{# ❌ MAUVAIS : désactive l'échappement automatique #}
<div>{{ userComment|raw }}</div>

{# ✅ BON : échappement contextuel automatique #}
<div>{{ userComment }}</div>
```

### 4) Secrets & Conteneurs — Docker / CI (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`)
```yaml
# ❌ MAUVAIS : secret en dur + image root non épinglée
FROM python:latest
ENV DB_PASSWORD="SuperSecretPassword123"

# ✅ BON : version épinglée, utilisateur non-root, secret injecté au runtime
FROM python:3.12-slim
USER appuser
# DB_PASSWORD fourni via gestionnaire de secrets / variables d'environnement CI
```
