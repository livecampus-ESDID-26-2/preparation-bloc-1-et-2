---
type: content
section: Partie 3 · Référentiel — règle 2/6
footer: À chaque appel, le serveur vérifie : qui es-tu, et as-tu droit à CETTE donnée ?
---

# Contrôle d'accès · C7

- SecureDev : droits utilisateurs trop larges (audit) · manque de contrôle d'accès sur l'API B
- Vérifié par : tests d'autorisation automatisés · check-list sécurité en revue de PR

| Interdit                                            | Obligatoire                                           |
| --------------------------------------------------- | ----------------------------------------------------- |
| Masquer un bouton côté front comme seule protection | Vérifier le droit côté serveur à chaque appel d'API   |
| Servir /clients/123 sans vérifier le propriétaire   | Contrôler que la ressource appartient à l'utilisateur |
| Donner tous les droits par défaut                   | Rôles + moindre privilège · refus par défaut          |

## Notes oral

- Le front peut toujours être contourné (Burp, curl) : seule la vérification serveur compte.
- IDOR = changer un identifiant dans l'URL pour voir les données d'un autre client.
- L'API B est exposée aux clients externes : un contrôle d'accès manquant expose les données de tous les clients.
- OWASP Top 10:2025 : A01 Broken Access Control.
