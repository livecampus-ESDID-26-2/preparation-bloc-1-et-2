---
type: content
section: Partie 2 · Analyse des failles
footer: CVSS 3.1 (NVD) — Constat -> Cause racine -> Risque métier -> Recommandation
---

# Zoom vulnérabilités & analyse  ·  C3

- Analyse réseau : scan Nessus DMZ + interne · revue des règles FW1/FW2 · corrélation alertes IDS/IPS -> pivot DMZ -> BDD, SMTP/DNS exposés
- Mise en place : convention signée · comptes d'audit dédiés · scans planifiés hors heures · contre-audit après correctifs

| ID | Faille | CVSS 3.1 | Niveau | Outil d'analyse | Cause racine |
|----|--------|----------|--------|-----------------|--------------|
| VULN-01 | SQLi app dossiers judiciaires | 8.8 | Élevée | Burp / ZAP + Semgrep | Concat SQL + BDD SUPERUSER |
| VULN-02 | API interservices sans auth | 9.1 | Critique | Burp / Postman | Pas de JWT / gateway |
| VULN-03 | XSS stocké portail public | 8.2 | Élevée | Burp / ZAP | Entrées non échappées, pas CSP |
| VULN-04 | CSRF API employés | 6.5 | Moyenne | Burp Repeater | Pas de jeton anti-CSRF |

## Notes oral

- Couvre Annexe 2 entière + Q2 sujet (outils d'analyse par vulnérabilité).
- Réseau (Q2) : points faibles = portail DMZ, SMTP, flux FW1/FW2, pivot vers BDD interne ; méthode = scan Nessus + revue règles + corrélation IDS.
- Mise en place : scans planifiés, comptes d'audit, fenêtre de maintenance, convention signée.
- P1 = VULN-01 et VULN-02 ; P2 = XSS ; P2/P3 = CSRF.
