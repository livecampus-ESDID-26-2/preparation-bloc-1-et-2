---
type: content
footer: Ne jamais déposer au CESTI un SI encore vulnérable : corriger les P1 d'abord, puis audit à blanc PASSI
section: Partie 4 · Feuille de route CSPN
---

# Feuille de route CSPN  ·  C5

- TOE : SI judiciaire (portail + app dossiers + API + BDD sensible) vX
- Nuance : CSPN = certification du produit / SI (CESTI ~25 j/h) · ISO 27001 = SMSI de l'organisation

| Phase | Délai | Contenu |
|-------|-------|---------|
| Remédiation P1–P2 | M1–M2 | SQLi, auth API, droits BDD, WAF |
| Documentation cible de sécurité | M3 | Biens, menaces EBIOS, fonctions de sécu (MFA, RBAC, TLS) |
| Audit à blanc PASSI | M4 | Validation indépendante avant CESTI |
| Évaluation CESTI (ANSSI) | M5–M6 | Rapport d'évaluation -> certificat CSPN |

## Notes oral

- Poser la distinction CSPN/ISO 27001 en une phrase : CSPN certifie le produit, ISO 27001 certifie l'organisation.
- Nommer le CESTI : laboratoire agréé ANSSI, ~25 jours-homme d'évaluation.
- EBIOS a produit les biens, menaces et hypothèses -> ils alimentent directement la cible de sécurité.
- Insister sur le planning réaliste : corriger d'abord les P1 avant tout dépôt CESTI.
