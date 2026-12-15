---
type: content
section: Partie 3 · Remédiation
footer: Chaque faille audit → correctif technique + règle référentiel + test auto.
---

# Résolution des failles connues · C7

- Ordre : SQLi sous 48 h → MFA sous 7 jours → droits et tests auto sous 1 mois

| Faille                          | Criticité | Où · délai                 | Correctif technique                                              | Règle du référentiel                       | Test automatisé                         |
| ------------------------------- | --------- | -------------------------- | ---------------------------------------------------------------- | ------------------------------------------ | --------------------------------------- |
| SQLi sur API exposées           | Critique  | API B + App A · 48 h       | Requêtes préparées partout + validation serveur des entrées      | Injections (slide 6)                       | SAST en PR + DAST (ZAP) en préprod      |
| Absence de MFA admins           | Élevée    | App A + consoles · 7 j     | MFA obligatoire pour tous les comptes admin                      | Auth & sessions (slide 8)                  | Test DAST de la connexion admin         |
| Droits utilisateurs trop larges | Moyenne   | API B · 1 mois             | RBAC + moindre privilège + contrôle du propriétaire côté serveur | Contrôle d'accès (slide 7)                 | Tests d'autorisation en CI              |
| Pas de tests sécu auto          | Moyenne   | App C puis toutes · 1 mois | Pipeline CI/CD avec gates bloquantes                             | Secrets, erreurs, composants (slides 9–11) | Gitleaks · SAST · SCA · DAST (slide 13) |

## Notes oral

- Lire le tableau ligne par ligne, de gauche à droite : la faille, où elle est, ce qu'on corrige, la règle qui l'empêche de revenir, le test qui le vérifie.
- Les délais sont ceux de la politique (slide 4) : critique 48 h, élevée 7 jours, moyenne 1 mois.
- SQLi : on corrige l'API B en premier car elle reçoit les flux de A et de C (slide 3).
- MFA : passer par l'IdP = un seul réglage pour toutes les applications, pas un développement par app.
- Droits : vérifier côté serveur que la ressource demandée appartient bien à l'utilisateur (anti-IDOR).
- Tests auto : on commence par l'App C (faille citée dans l'annexe 3), puis on généralise à A et B.
- Phrase : « Former sans corriger laisse les failles ouvertes ; corriger sans former les fait revenir. »
