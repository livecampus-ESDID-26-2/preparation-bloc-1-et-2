# Fiche C8 — Organiser une veille technique, juridique et réglementaire

> **Compétence officielle (RNCP37173BC02) :** *« Évaluer les dernières vulnérabilités connues et les opportunités technologiques, en organisant une veille axée juridique, réglementaire et technique, afin de répondre aux enjeux de sécurité de l'entreprise. »*
>
> **Sources de cours :** `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 1) (cadre législatif France, acteurs), `chapitre-2` (menace cyber), `chapitre-3` (partage d'information), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 2) (RGPD, ISO 27001, CCPA), `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ C, D), `09-banque-references.md`.

---

## 1. Les 3 axes obligatoires de la veille

### A. Veille technique (vulnérabilités & menaces)
- **CERT-FR** (`cert.ssi.gouv.fr`) : avis, alertes et bulletins d'actualité de l'ANSSI (référence n° 1 en France).
- **CVE / NVD** (National Vulnerability Database) : base officielle des vulnérabilités avec score **CVSS**.
- **CISA KEV** (*Known Exploited Vulnerabilities*) & **EPSS** : savoir quelles CVE sont **activement exploitées** sur le terrain (priorisation).
- **Avis éditeurs & écosystèmes** : GitHub Security Advisories, Symfony/PHP, Node/npm, Python, Docker, éditeurs cloud.
- **Communautés & référentiels** : OWASP, MITRE ATT&CK.

### B. Veille juridique et réglementaire (`Remédiation ch.1`, `Stratégie-SI ch.2`)
- **RGPD** & **CNIL** : protection des données personnelles, *Privacy by Design* (art. 25), sécurité des traitements (art. 32), **notification de violation sous 72 h** (art. 33), amendes jusqu'à 20 M€ ou 4 % du CA mondial.
- **Directive NIS2** : renforce les obligations de gestion des risques, sécurité de la chaîne d'approvisionnement et **notification d'incident (alerte précoce 24 h, notification 72 h)** pour les entités essentielles (EE) et importantes (EI).
- **Cyber Resilience Act (CRA)** *(règlement européen — clé pour les éditeurs de logiciels)* : impose la sécurité par conception, un **SBOM**, la gestion des vulnérabilités sur tout le cycle de vie et la notification des vulnérabilités activement exploitées (obligations de signalement dès septembre 2026, application complète fin 2027).
- **LPM (Loi de Programmation Militaire)** : obligations strictes pour les **OIV** (Opérateurs d'Importance Vitale).
- **DORA** : résilience opérationnelle numérique pour le secteur financier.
- **Code pénal (art. 323-1 à 323-8)** : atteintes aux STAD (encadre aussi légalement les audits et pentests).

### C. Veille sur les opportunités technologiques
L'énoncé cite explicitement *« les opportunités technologiques »* :
- Évaluer les nouveaux outils et standards qui renforcent la sécurité tout en réduisant la friction développeur : **Passkeys / WebAuthn**, gestionnaires de secrets modernes (Vault), outils **SAST/SCA nouvelle génération**, génération automatique de **SBOM**, **WAF / RASP**, analyse assistée par IA (en évaluant aussi ses risques : fuite de code source, hallucinations).

---

## 2. Comment organiser concrètement un dispositif de veille

Une veille sans processus finit en boîte mail pleine non lue. Il faut un **circuit en 5 étapes**, toujours **ciblé sur la cartographie applicative** de l'entreprise :

```mermaid
flowchart LR
  A["1. Collecte ciblée<br/>(RSS, CERT-FR, Dependabot, CNIL)"] --> B["2. Filtrage<br/>(Croisement avec la cartographie / SBOM)"]
  B --> C["3. Qualification<br/>(CVSS + EPSS + Exposition)"]
  C --> D["4. Action<br/>(Ticket Jira / Patch / Mise à jour PSSI ou C7)"]
  D --> E["5. Diffusion<br/>(Alerte urgente ou bulletin mensuel)"]
```

### Tableau d'organisation type (prêt pour l'étude de cas)

| Axe | Sources | Outils de collecte | Fréquence | Responsable | Sortie / Action |
|---|---|---|---|---|---|
| **Vulnérabilités critiques** | CERT-FR, CISA KEV, GitHub Advisories | Flux RSS (Feedly/Inoreader), bot Slack/Teams, **Dependabot / Trivy** | **Quotidienne / temps réel** | RSSI + DevSecOps | Ticket P1 si stack concernée (patch < 48 h) |
| **Technologique & OWASP** | OWASP, blogs sécu, éditeurs frameworks | Agrégateur RSS, newsletters sécu | **Mensuelle** | Security Champions + Architecte | Mise à jour du **référentiel C7**, POC d'outils |
| **Juridique & Réglementaire** | ANSSI, CNIL, Légifrance, EUR-Lex | Alertes CNIL/ANSSI, newsletter juridique | **Trimestrielle** | DPO + Juridique + RSSI | Mise à jour **PSSI (C6)**, plan de mise en conformité |

---

## 3. Règle d'or pour l'oral

- **Une veille utile est filtrée par le SBOM / la cartographie** : inutile d'alerter une équipe PHP/Symfony sur une faille Java Spring, sauf si un outil tiers l'utilise.
- **Une veille doit produire une action traçable** : soit un ticket de correction, soit une mise à jour du référentiel C7 / de la PSSI C6, soit un thème d'atelier de formation C10.
