---
type: content
section: Partie 1 · Analyse de risques EBIOS RM
footer: On protège les dossiers judiciaires et la continuité de la justice — pas uniquement les serveurs.
---

# EBIOS RM — Valeurs métier, biens supports & socle  ·  C2

- VM1 : Dossiers judiciaires (juges, avocats, admins) — BDD sensible — Gravité 4 — C/I/T
- VM2 : Portail public des affaires — Portail web DMZ — Gravité 3 — D/I
- VM3 : Échanges interservices (partenaires) — API interservices — Gravité 4 — C/I
- Socle ANSSI (0–3) : authentification API (1/3) · MCO/patchs (1/3) · séparation DMZ/interne (2/3) · logs centralisés (1/3)
- Faiblesses socle -> justifient les scénarios d'attaque (ateliers 3 & 4)

## Notes oral

- Valeur métier ≠ bien support : dossiers judiciaires (VM) ≠ serveur BDD (BS).
- Gravité 4 sur VM1 : violation RGPD, risque pénal, rupture de confiance publique.
- Le socle faible sur l'authentification API et les logs valide les scénarios suivants.
- DICT : Confidentialité dominante sur VM1/VM3, Disponibilité sur VM2.
