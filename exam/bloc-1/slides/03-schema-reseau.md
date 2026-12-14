---
type: content
section: Partie 1 · Périmètre technique (Annexe 1)
footer: Annexe 1 — 3 zones · 2 pare-feu · IDS/IPS · surface d'attaque = services web en DMZ
---

# Schéma réseau — Annexe 1

![Schéma informatique Ministère de la Justice](../contenu/annexe1-schema-reseau.png)

- Gauche : réseau interne (postes, applis, messagerie) · Centre : DMZ (portail web, app dossiers, SMTP, DNS) · Droite : Internet
- Double pare-feu + IDS/IPS · Pivot critique : compromission d'un service DMZ -> BDD sensible

## Notes oral

- Montrer les 3 zones du sujet : interne / DMZ (passerelle Internet sécurisée) / Internet.
- Surface d'attaque : services web en DMZ — app dossiers judiciaires (SQLi) et portail public (XSS).
- Points positifs : double cloisonnement FW + IDS/IPS — à citer avant les failles.
- Risque : si un service DMZ tombe, latéralisation vers les serveurs critiques (BDD sensible).
- L'app dossiers et l'API ne sont pas dessinées sur le schéma : elles sont décrites dans le texte de l'Annexe 1.
