---
type: content
section: Partie 2 · Analyse des failles
footer: Scores CVSS 3.1 (NVD) — Critique >=9.0 · Élevée 7.0-8.9 · Moyenne 4.0-6.9
---

# Synthèse d'audit & analyse des écarts  ·  C3

- Priorisation = CVSS 3.1 (NVD) × exposition × gravité VM : 1 critique · 2 élevées · 1 moyenne -> P1 = API + SQLi
- OWASP Top 10:2025 : https://owasp.org/Top10/2025/
- Calculateur CVSS 3.1 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator
- Points positifs : double firewall DMZ/interne · IDS/IPS · BDD publique/sensible séparées

| Faille | Ref. OWASP | CVSS 3.1 | Niveau | Statut ANSSI |
|--------|-----------|----------|--------|--------------|
| Injection SQL app dossiers | A05:2025 | 8.8 | Élevée | Non conforme |
| API sans authentification | A07:2025 | 9.1 | Critique | Non conforme |
| XSS stocké portail public | A05:2025 | 8.2 | Élevée | Non conforme |
| CSRF API employés | A01:2025 | 6.5 | Moyenne | Non conforme |

## Notes oral

- Toujours citer les points positifs (firewall, séparation BDD) pour être crédible.
- En l'état : 0 chance de passer la CSPN -> c'est le message à faire passer à la direction.
- Préciser que les scores sont en **CVSS 3.1** (calculateur NVD), pas v2 ni v4.
- SQLi = 8.8 (PR:L : app réservée aux utilisateurs authentifiés) mais P1 : extraction directe de la BDD sensible (VM1).
