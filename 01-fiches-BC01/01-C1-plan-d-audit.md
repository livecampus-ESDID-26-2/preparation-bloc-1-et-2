# Fiche C1 — Définir un plan d'audit

> **Compétence officielle (RNCP37173BC01) :** *« Définir un plan d'audit adapté en termes de moyens, ressources, organisation et contraintes réglementaires, par l'application d'une méthodologie d'audit, afin de déterminer précisément les failles et non conformités des applications d'un système d'information. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 1) (§ A à I), `chapitre-5` (§ A, B, C, H), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ A).

---

## 1. Définition et différence avec un simple scan

Un **audit technique de sécurité** est une **évaluation approfondie, structurée, encadrée et documentée** des mécanismes techniques de protection d'un SI. Il se distingue d'un simple scan automatisé : le scan liste des failles potentielles brutes (avec faux positifs), tandis que l'audit **qualifie l'exploitabilité**, **contextualise le risque métier**, évalue l'efficacité des contrôles et débouche sur des **recommandations priorisées**.

---

## 2. Les 5 étapes clés d'un audit (`chapitre-1 § E`)

1. **Préparation et cadrage** : objectifs, périmètre, méthodes, contraintes, planning, validation formelle.
2. **Collecte d'informations** : architecture, technologies, flux, documentation, entretiens.
3. **Analyse et tests techniques** : identification des vulnérabilités et mesure de l'exploitabilité.
4. **Analyse des résultats** : qualification, évaluation des risques et impacts, corrélation ANSSI/ISO.
5. **Rapport et restitution** : rapport détaillé + restitution adaptée aux parties prenantes (direction vs techniciens).

---

## 3. Types d'audits et approches méthodologiques

### Selon le commanditaire et l'objectif (`chapitre-1 § B`)
- **Audit interne** : équipes internes (bonne connaissance du SI, régulier, moins cher ; limite : manque d'indépendance).
- **Audit externe** : prestataire indépendant, idéalement qualifié **PASSI** par l'ANSSI (regard neuf, impartial, crédible auprès de tiers ; limite : coût, ponctuel).
- **Audit de conformité** : vérifie le respect d'exigences précises (ISO 27001, RGPD, NIS2, cible de sécurité CSPN).

### Approches de connaissance (`chapitre-1 § G`)

| Approche | Connaissance préalable | Objectif | Limites |
|---|---|---|---|
| **Boîte noire** | Aucune | Simuler un attaquant externe réel | Couverture partielle, temps perdu en reconnaissance |
| **Boîte grise** | Partielle (comptes, schéma global) | Simuler un utilisateur authentifié / bon compromis réalisme-profondeur | Moins exhaustive que la boîte blanche |
| **Boîte blanche** | Complète (architecture, configs, code source) | Exhaustivité maximale (revue de code/config, failles logiques) | Ne reflète pas un attaquant externe, plus coûteuse |

### Méthodes complémentaires (`chapitre-1 § G`)
- Revue de configuration des systèmes et équipements réseau ;
- Analyse de code source ou de composants applicatifs (SAST / revue manuelle) ;
- Tests d'intrusion ciblés (pentest) ;
- Analyse des journaux et mécanismes de traçabilité.

---

## 4. Contenu obligatoire d'une fiche de préparation / plan d'audit (`chapitre-5 § A`)

Structure prête à recopier le jour de l'épreuve :

1. **Informations générales** : organisation, date, auditeur/prestataire, contact principal.
2. **Contexte** : motif (préventif, réglementaire, incident, **préparation CSPN**), enjeux, contraintes.
3. **Objectifs** : évaluer la maturité, identifier les vulnérabilités exploitables, mesurer les écarts au référentiel, produire des recommandations priorisées.
4. **Périmètre** *(critique techniquement et juridiquement — validé par écrit)* :
   - **Inclus** : applications, API, serveurs, réseau, environnements (prod / préprod / recette).
   - **Exclus** : systèmes explicitement hors périmètre (tiers, hébergeurs non autorisés, prod critique si tests en préprod).
5. **Méthodes et outils retenus** : boîte noire/grise/blanche, techniques autorisées, outils (**Nessus** pour l'infra/systèmes, **Burp Suite** / **OWASP ZAP** pour le web, **Bandit/Semgrep/SonarQube** pour le code, **Trivy** pour les conteneurs).
6. **Contraintes et règles d'engagement** : plages horaires autorisées, interdictions (DoS, exploitation destructive, compromission durable), procédure d'arrêt d'urgence (*kill switch*).
7. **Moyens, ressources et planification** : jours-homme, profils, calendrier réaliste, jalons de suivi.
8. **Contraintes réglementaires et juridiques** : autorisation écrite (Code pénal art. 323-1 STAD), confidentialité (NDA), protection des données personnelles manipulées (**RGPD**), **NIS2** si applicable.
9. **Communication et validation** : réunion de lancement, points de suivi, restitution finale, **signatures**.

---

## 5. Check-list de pré-audit (`chapitre-5 § B`)

Avant de lancer le moindre test :
- [ ] Périmètre formellement signé (convention d'audit / lettre d'autorisation)
- [ ] Accès techniques et comptes de test disponibles (si boîte grise/blanche)
- [ ] Documentation technique reçue (architecture, flux, inventaire)
- [ ] Équipes techniques et contact d'urgence disponibles
- [ ] Plages horaires et IP sources des auditeurs validées (pour éviter un faux positif SOC/WAF)

---

## 6. Référentiels d'audit à citer devant le jury

- **PASSI** (ANSSI) : référentiel des prestataires d'audit (5 portées : architecture, configuration, code source, tests d'intrusion, organisationnel/physique).
- **OWASP WSTG** (*Web Security Testing Guide*) : méthodologie de test d'applications web.
- **OWASP ASVS** (*Application Security Verification Standard*) : liste d'exigences vérifiables par niveaux (L1, L2, L3).
- **ISO 19011** : lignes directrices pour l'audit des systèmes de management.
