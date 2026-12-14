---
type: content
section: Partie 1 · Analyse de risques EBIOS RM
footer: EE.1 et EE.4 s'appuient sur l'Annexe 2 · EE.2 et EE.3 = hypothèses d'audit à vérifier
---

# Menaces & scénarios d'attaque  ·  C2

- SR1 : Cybercriminel — exfiltration dossiers judiciaires (Motivation 3, Ressources 3) — retenu
- SR2 : Insider malveillant (avocat / admin) — modification de dossier (Motivation 2, Ressources 2) — retenu
- Scénario prioritaire : SQLi app dossiers (DMZ) -> latéralisation -> exfiltration BDD sensible
- EE.1 Connaître : SQLi sur le champ de recherche de l'app dossiers judiciaires (Burp / payload `' OR 1=1--`)
- EE.2 Rentrer : pivot vers la BDD sensible via un compte applicatif sur-privilégié
- EE.3 Trouver : extraction comptes admin / credentials sans alerte (logs non centralisés)
- EE.4 Exploiter : exfiltration des dossiers, ou directement via l'API interservices sans auth

## Notes oral

- EE.1 = SQLi de l'Annexe 2 ; EE.4 = fuite via API de l'Annexe 2 ; EE.2 et EE.3 = hypothèses d'audit (droits BDD, logs) à confirmer pendant l'audit.
- Vraisemblance élevée : app dossiers hébergée en DMZ, champ de recherche non sécurisé.
- SR2 (insider) rappelle qu'un défaut RBAC permet des modifications internes non autorisées (lien CSRF).
- Causes racines : absence de requêtes préparées + compte BDD sur-privilégié + pas de SIEM.
