---
type: content
section: Partie 3 · Référentiel — règle 3/6
footer: Un mot de passe volé ne doit pas suffire : MFA sur tous les comptes administrateurs.
---

# Authentification & sessions  ·  C7

- SecureDev : aucun MFA pour les administrateurs (audit, élevée) · App A et consoles d'administration
- Vérifié par : configuration centralisée de l'IdP · tests DAST sur la session · revue de PR

| Interdit | Obligatoire |
|---|---|
| Compte admin protégé par un mot de passe seul | MFA obligatoire via l'IdP (application TOTP ou clé FIDO2) |
| Mots de passe stockés en clair ou en MD5 | Hachage lent et salé (Argon2id ou bcrypt) |
| Cookie de session lisible par JavaScript | Cookie HttpOnly · Secure · SameSite + expiration courte |

## Notes oral

- MFA = un deuxième facteur (téléphone, clé physique) : le vol du mot de passe ne suffit plus.
- IdP = fournisseur d'identité central : le MFA se configure une fois pour toutes les applications.
- HttpOnly bloque le vol du cookie par XSS ; SameSite limite le CSRF.
- OWASP Top 10:2025 : A07 Authentication Failures.
