---
type: content
section: Partie 3 · Référentiel — règle 5/6
footer: L'utilisateur voit un message neutre ; le détail part dans des logs protégés.
---

# Gestion des erreurs & journalisation  ·  C7

- SecureDev : surveillance continue demandée sur le flux C ↔ API B (annexe 3) — sans logs, pas de détection
- Vérifié par : DAST (messages d'erreur exposés) · revue de PR · alertes en production

| Interdit | Obligatoire |
|---|---|
| Afficher la stack trace ou l'erreur SQL à l'utilisateur | Message générique + identifiant d'erreur |
| Journaliser mots de passe, tokens ou données clients | Journaliser les événements de sécurité, sans données sensibles |
| Laisser l'accès ouvert quand une erreur survient | Échec sécurisé : en cas d'erreur, l'accès est refusé |

## Notes oral

- Une erreur SQL affichée aide l'attaquant à construire sa SQLi : elle révèle tables et colonnes.
- Événements de sécurité à journaliser : connexions, échecs, refus d'accès, changements de droits.
- Les logs alimentent la surveillance continue de l'API B (alertes en cas de rafale de refus).
- OWASP Top 10:2025 : A09 Logging & Alerting · A10 Mishandling of Exceptional Conditions.
