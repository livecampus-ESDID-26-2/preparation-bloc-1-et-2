# Couverture sujet BC01 ↔ slides

> Vérification par rapport à [`sujet-bc01.md`](sujet-bc01.md)  
> Support : `slides/` → `output/MASIA-Antoine-soutenance-bloc-1.pptx`  
> Numérotation : 11 slides (01 titre … 11 sources)

## Objectifs globaux du sujet

| Attendu | Couvert ? | Où |
|---------|-----------|-----|
| 1. Identifier les vulnérabilités | Oui | 05, 06, 07 |
| 2. Évaluer les risques | Oui | 04, 05 (EBIOS) |
| 3. Actions correctrices | Oui | 08 |
| Méthodologie basée CSPN | Oui | 01, 09 |
| Nom / prénom sur les travaux | Oui | 01 (MASIA Antoine) + fichier `MASIA-Antoine-soutenance-bloc-1.pptx` |

## Partie 1 — Identification des menaces

| Question du sujet | Couvert ? | Slide |
|-------------------|-----------|-------|
| Types de failles les plus probables | Oui | 05, 06 (+ Annexe 2) |
| Outils et techniques **par type** de faille | Oui | **02** (tableau) |
| Quels outils pour les identifier | Oui | 02 |
| Comment prioriser | Oui | **06** (CVSS 3.1 × exposition × gravité VM -> P1 = API + SQLi) |
| Tests supplémentaires systèmes critiques | Oui | **02** (visible) · 07 · 09 (contre-audit, audit à blanc PASSI) |

## Partie 2 — Analyse des failles

| Question du sujet | Couvert ? | Slide |
|-------------------|-----------|-------|
| Outils d'analyse par vulnérabilité | Oui | **07** (colonne Outil d'analyse) |
| Analyser les points faibles du **réseau** | Oui | **07** (Nessus, revue FW1/FW2, corrélation IDS/IPS) · 02 · 03 · 08 |
| Comment les mettre en place | Oui | **07** (convention, comptes d'audit, scans planifiés, contre-audit) · 08 |

## Partie 3 — Actions correctrices

| Question du sujet | Couvert ? | Slide |
|-------------------|-----------|-------|
| Solutions pour corriger **chaque faille** | Oui | **08** (SQLi, API, XSS, CSRF : 1 ligne corrective chacune) |
| Exemples du sujet : mises à jour, segmentation, politiques d'accès, monitoring | Oui | **08** (patchs, FW/segmentation, moindre privilège + MFA + revue des droits, SIEM) |
| Sécurité des **communications** (réseaux + API) | Oui | **08** (JWT/gateway, TLS/mTLS, segmentation FW) |
| Mesures **préventives** (ne pas réapparaître) | Oui | 08 (SAST/SCA, WAF, CSP, SIEM, PSSI, formation) |

## Partie 4 — Compte rendu & conclusion

| Attendu | Couvert ? | Slide |
|---------|-----------|-------|
| Structuration des 3 parties | Oui | Fil 01→10 |
| Recommandations stratégiques | Oui | 10 |
| Standards / politiques internes | Oui | 10 |

## Annexe 1 — Schéma & actifs

| Élément | Couvert ? | Slide / notes |
|---------|-----------|---------------|
| 3 zones (interne / DMZ / Internet) | Oui | **03** (image Annexe 1) |
| Double pare-feu | Oui | 03, 06 |
| IDS/IPS | Oui | 03, 06, 08 (SIEM) |
| Portail web DMZ | Oui | 03, 04, 06 |
| App dossiers judiciaires (DMZ) | Oui | 03, 05, 06, 07 |
| API interservices | Oui | 04, 06, 07, 08 |
| BDD sensible / publique | Oui | 04, 05 |
| SMTP / DHCP-DNS | Faible | Schéma slide 03 + notes ; non détaillé à l'oral |

## Annexe 2 — 4 failles (localisation conforme au sujet)

| Faille | Où (sujet) | Slide |
|--------|-----------|-------|
| SQLi | App gestion des dossiers judiciaires | 02, 05, 06, 07, 08 |
| XSS | Portail public | 02, 06, 07, 08 (échappement + CSP, WAF) |
| CSRF | API interne employés | 02, 06, 07, 08 (jeton anti-CSRF + SameSite) |
| API non sécurisée | API interservices | 02, 05 (EE.4), 06, 07, 08 |

## Compétences BC01

| Compétence | Slide |
|------------|-------|
| C1 Plan d'audit | 02, 03 |
| C2 EBIOS / menaces | 04, 05 |
| C3 Écarts / rapport | 06, 07 |
| C4 Plan d'action 4 cases | 08 |
| C5 CSPN / cible | 09 |
| Synthèse stratégique | 10 |
| Sources | 11 |

## Verdict

**Couverture fonctionnelle : complète** sur les 4 parties + Annexe 1 (schéma slide 03) + Annexe 2 (failles localisées comme dans le sujet) + C1–C5.  
Point d'attention : EE.2 et EE.3 (slide 05) sont des **hypothèses d'audit**, pas des faits du sujet — à dire à l'oral.
