---
type: content
section: Partie 3 · Automatisation — étape 4/6
footer: Le DAST attaque l'application qui tourne, comme un pirate — mais avant la production.
---

# Étape 4 · Préproduction (DAST)  ·  C7

- C'est quoi : tester l'application déployée en préproduction, de l'extérieur, sans voir le code
- Outil : OWASP ZAP en mode automatisé (scan de base, puis scan avec un compte connecté)
- Ce que ça détecte : SQLi et XSS réellement exploitables · en-têtes de sécurité manquants · sessions faibles
- Différence avec le SAST : le SAST lit le code ; le DAST teste l'application en fonctionnement
- Si ça échoue : pas de déploiement en production
- SecureDev : priorité aux apps exposées A et B (SQLi, MFA, contrôle d'accès)

## Notes oral

- DAST = Dynamic Application Security Testing.
- SAST et DAST se complètent : le SAST trouve plus de cas, le DAST confirme ce qui est vraiment exploitable.
- La préproduction utilise des données fictives ou anonymisées : on n'attaque jamais les vraies données clients.
- Le scan connecté permet de tester les pages réservées aux utilisateurs, là où se trouvent les failles d'accès.
