---
type: content
section: Partie 3 · Référentiel
footer: Security by Design = règles vérifiables dans le code et les PR.
---

# Référentiel « développeur sécurité »  ·  C7

- Injections : requêtes préparées / ORM · validation des entrées · pas de concat SQL
- Accès : contrôles côté serveur (anti-IDOR) · RBAC · jamais confiance au front seul
- Auth : MFA admin · mots de passe robustes · sessions HttpOnly / Secure / SameSite
- Secrets : coffre / variables d'env · interdiction en Git · hook pre-commit · jamais envoyés à une IA
- Erreurs : pas de stack trace en prod · logs sécu sans données sensibles
- Composants : frameworks / ORM maintenus · bibliothèques validées par SCA · IdP pour le MFA

## Notes oral

- Le référentiel répond aux failles A/B : validation + contrôle d'accès + MFA.
- Slide de synthèse : annoncer les 6 familles en 30 s, chacune est détaillée slides 6 à 11.
- Protocoles = ce que le sujet demande : règles de développement sécurisé applicables dès demain.
- Wiki Git versionné = source de vérité unique pour les 50 collab.
