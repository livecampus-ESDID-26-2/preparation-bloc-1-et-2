# Fiche C2 — Conduire une analyse de sécurité et d'analyse de risques

> **Compétence officielle (RNCP37173BC01) :** *« Conduire une analyse de sécurité de l'information et des données des applications d'un système d'information, en s'appuyant sur un plan d'audit, afin d'identifier les risques et menaces et d'en dégager les causes. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 2) (§ A à F), `chapitre-3` (§ A, B), `chapitre-5` (§ H), `12-cours-de-reference/02-ebios-rm-metaltech.md`, `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Rapport Trivy/Bandit), `12-cours-de-reference/05-pratique-devsecops-php-pentest.md` (Pentest SQLi), `09-banque-references.md`.

---

## 1. Les deux volets de C2

Pour valider C2, il faut articuler **deux démarches complémentaires** :
1. **L'analyse de risque** (vue métier & menaces : **EBIOS RM**, voir `00-synthese-ebios-rm.md`) : qu'est-ce qui est critique, qui attaque, par quel scénario, avec quelle gravité et quelle vraisemblance ?
2. **L'exécution de l'audit technique** (vue terrain & vulnérabilités) : collecte, reconnaissance, cartographie, scan, tests d'exploitation contrôlés, recherche des causes racines.

---

## 2. Exécution de l'audit technique (`chapitre-2`)

### A. Collecte d'informations et reconnaissance
- **Collecte** : documentation d'architecture, entretiens équipes, revue des configurations, observation des services exposés.
- **Reconnaissance passive** : sans interaction directe avec la cible (OSINT, DNS, certificats, infos publiques). Aucun impact, faible risque de détection, mais vision partielle.
- **Reconnaissance active** : interaction directe (requêtes réseau, scan de ports Nmap, bannières, versions). Précise mais intrusive → **strictement dans le périmètre autorisé**.

### B. Cartographie du réseau et des systèmes
Représenter de façon intelligible : équipements réseau (routeurs, pare-feu, switchs), serveurs et services, relations entre composants, flux internes/externes, **points d'exposition Internet**. Elle sert de preuve et de support de communication dans le rapport.

### C. Analyse des vulnérabilités et outils
Familles de vulnérabilités (`chapitre-2 § D`) :
- Erreurs ou insuffisances de configuration ;
- Logiciels / composants obsolètes ou non corrigés ;
- Mécanismes d'authentification faibles ;
- Contrôles d'accès mal implémentés (IDOR, élévation de privilèges) ;
- Failles applicatives (**OWASP Top 10** : injections SQL/XSS, Broken Access Control, Cryptographic Failures, SSRF, Security Misconfiguration…).

**Outils vus dans les cours de référence :**

| Type d'analyse | Outil | Usage précis (issu des cours/projets) |
|---|---|---|
| Scan d'infrastructure | **Nessus** | Vulnérabilités connues OS/services, versions obsolètes, configurations (`Méthodologie-Audit ch.5`) |
| Audit applicatif web / DAST | **Burp Suite** / **OWASP ZAP** | Interception HTTP(S), injections, authentification, sessions, logique métier (`Méthodologie-Audit ch.5`) |
| Analyse statique / SAST | **Bandit** (Python), **SonarQube**, **Semgrep** | Lecture du code source sans exécution (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |
| Analyse dépendances & conteneurs / SCA | **Trivy** | CVE dans les images Docker et librairies (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |
| Exploitation manuelle ciblée | Tests manuels (ex. SQLi `admin' --`) | Confirmation d'exploitabilité (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) |

### D. Tests d'exploitation contrôlés (`chapitre-2 § E`)
- **Objectif :** confirmer qu'une vulnérabilité théorique est **réellement exploitable** et mesurer son impact **DICT** (Disponibilité, Intégrité, Confidentialité, Traçabilité).
- **Règles strictes :** respect du périmètre, **aucune dégradation**, **aucune compromission durable**. On prouve le risque (PoC), on ne détruit rien.

---

## 3. Qualification, cotation et recherche des causes racines (`chapitre-3 § A–B`)

### Priorisation des risques
Critères du cours (`chapitre-3 § B`) :
1. Criticité des actifs concernés (valeurs métier / biens supports) ;
2. Impact potentiel sur la **Confidentialité, Intégrité, Disponibilité** ;
3. Facilité d'exploitation (score **CVSS** 0–10 + probabilité **EPSS** / catalogue **CISA KEV**) ;
4. Niveau d'exposition (Internet vs réseau interne isolé) ;
5. Conséquences métiers, juridiques (RGPD, NIS2) ou financières.

> **Exemple concret tiré de mes projets (`09-banque-references.md`) :** une CVE CVSS 9.8 sur une base MariaDB isolée en réseau interne `backend` est moins urgente qu'une CVE CVSS 7.5 sur un frontal web exposé sur Internet.

### Dégager les causes racines (exigence explicite de C2)
Le jury vérifie que tu ne t'arrêtes pas au **symptôme**. Toujours relier chaque faille à sa **cause profonde** (méthode des *5 pourquoi*) :

| Constat (symptôme technique) | Cause racine (technique / organisationnelle) |
|---|---|
| Injection SQL sur `/login` (`admin' --`) | Concaténation SQL sans requêtes préparées + absence de revue de code et de SAST dans la CI |
| 96 CVE critiques dans les images Docker (`12-cours-de-reference/05-pratique-devsecops-php-pentest.md`) | Images de base non mises à jour + absence de processus MCO et de scan Trivy bloquant en CI |
| Accès libre aux automates Siemens S7 (`MetalTech`) | Absence de segmentation IT/OT (VLAN unique) + gouvernance sécurité inexistante |
| Mots de passe faibles / partagés sur Post-it (`MetalTech`) | Absence de politique de mots de passe (ANSSI) et de sensibilisation des équipes |

---

## 4. Documentation des constatations (`chapitre-2 § F`)

Chaque constat doit être :
- **Clair, précis et factuel** ;
- Appuyé par des **preuves techniques** (requête/réponse HTTP, capture, extrait de log ou de code) ;
- **Localisé** dans le périmètre audité (URL, composant, version) ;
- Associé à un **niveau de gravité** et à un **scénario d'exploitation** (lien avec d'autres vulnérabilités pour former une chaîne d'attaque).
