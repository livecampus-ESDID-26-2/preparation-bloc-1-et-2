---
type: content
section: Partie 3 · Référentiel — règle 1/6
footer: Une saisie utilisateur n'est jamais du code : requête préparée + validation côté serveur.
---

# Injections (SQLi / XSS) · C7

- SecureDev : SQLi critique sur les API exposées (API B) · pas de validation des entrées sur l'App A
- Vérifié par : SonarQube & ZAP

| Interdit                                              | Obligatoire                                               |
| ----------------------------------------------------- | --------------------------------------------------------- |
| Coller la saisie dans la requête : "… WHERE id=" + id | Requête préparée ou ORM : WHERE id = ? avec paramètre lié |
| Compter sur le front pour valider les champs          | Valider côté serveur : type, longueur, liste blanche      |

## Notes oral

- C'est la faille la plus grave de l'audit (critique) : elle touche directement l'API B, le point central.
- Requête préparée = la requête et la donnée voyagent séparément ; la base ne peut pas exécuter la saisie.
- XSS = même famille (injection dans le navigateur) : se corrige par l'échappement de la sortie.
- OWASP Top 10:2025 : A05 Injection.
