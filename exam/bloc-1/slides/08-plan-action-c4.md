---
type: content
section: Partie 3 · Actions correctrices
footer: 4 cases C4 (Tech/Org × Correctif/Préventif) + communications réseau/API + monitoring continu
---

# Plan d'action correctif & préventif  ·  C4

| Action | Case C4 | Délai | Responsable | KPI |
|--------|---------|-------|-------------|-----|
| Requêtes préparées PDO/ORM (app dossiers) | Tech. correctif P1 | < 15 j | Lead Dev | Burp/ZAP 0 SQLi |
| Auth JWT + API Gateway | Tech. correctif P1 | < 15 j | Architecte SI | 401 sans token |
| Moindre privilège BDD + MFA comptes admin | Tech. correctif P1 | < 7 j | Admin BDD / IAM | 0 SUPERUSER |
| TLS 1.3 / mTLS API partenaires | Tech. correctif P1 | < 15 j | Architecte SI | 0 flux HTTP clair |
| Échappement + CSP (portail) · jeton anti-CSRF + SameSite (API employés) | Tech. correctif P2 | < 30 j | Lead Dev | 0 XSS / CSRF au retest |
| Mises à jour (patchs) + revue FW + segmentation | Tech. correctif P2 | < 30 j | Admin sys / réseau | 0 CVE critique Nessus · pivot bloqué |
| SAST/SCA CI + WAF + SIEM (IDS/IPS) | Tech. préventif P2 | < 30 j | DevOps / SOC | Build bloqué CVSS>7 |
| Revue des droits + procédure CNIL 72 h | Org. correctif P1 | < 15 j | RSSI / DPO | Procédure validée |
| PSSI applicative + formation OWASP | Org. préventif P3 | < 60 j | RSSI | PSSI signée |

## Notes oral

- Q3 sujet : une correction par faille de l'Annexe 2 (SQLi, API, XSS, CSRF) + communications réseaux/API (TLS/mTLS, gateway, FW) + préventif (SAST, WAF, SIEM, PSSI).
- Exemples cités par le sujet tous présents : mises à jour, segmentation réseau, politiques d'accès renforcées (moindre privilège, MFA, revue des droits), monitoring (SIEM).
- Les 4 cases sont visibles dans la colonne « Case C4 » : Tech. correctif / Tech. préventif / Org. correctif / Org. préventif.
- Monitoring continu : SIEM + IDS/IPS déjà présents (Annexe 1) à brancher et alerter.
- Tests supplémentaires : contre-audit Burp après P1 + audit à blanc PASSI (slide CSPN).
