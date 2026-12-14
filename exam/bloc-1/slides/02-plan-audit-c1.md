---
type: content
section: Partie 1 · Identification des menaces
footer: Convention d'audit signée obligatoire — art. 323-1 Code pénal (STAD)
---

# Plan d'audit & cadre légal  ·  C1

- Commanditaire : Ministère de la Justice — RSSI / DSI · IN : apps web, API, BDD, réseau (Annexe 1) · OUT : postes clients, partenaires externes
- Approche : boîte grise + revue de code · boîte noire portail public · tests sup. : contre-audit, audit à blanc PASSI
- Cadre légal : art. 323-1 https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052655
- RGPD : https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=fr · NIS2 : https://eur-lex.europa.eu/eli/dir/2022/2555/oj?locale=fr

| Faille probable | Outil d'identification | Technique |
|-----------------|------------------------|-----------|
| SQLi (app dossiers) | Burp Suite / OWASP ZAP | Fuzzing champ de recherche, payloads OR 1=1 |
| XSS (portail public) | Burp / ZAP + navigateur | Injection script, cookies |
| CSRF (API employés) | Burp (Repeater) | Requête forgée sans token |
| API sans auth | Burp / Postman | Appel sans JWT, enum endpoints |
| Réseau / FW / IDS | Nessus + revue règles FW | Scan CVE, tests segmentation DMZ |

## Notes oral

- Répondre ici aux Q1 du sujet : types de failles + outils + techniques par type.
- Art. 323-1 : sans convention = infraction ; al. 3 aggravé si STAD de données perso de l'État.
- Analyse réseau : Nessus sur DMZ/interne + revue règles des 2 pare-feu + vérification IDS/IPS (Annexe 1).
- Tests supplémentaires critiques : contre-audit après correctifs, audit à blanc PASSI, retest segmentation.
