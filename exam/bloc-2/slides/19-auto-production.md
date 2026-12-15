---
type: content
section: Partie 3 · Automatisation — étape 6/6
footer: La sécurité continue après la mise en ligne : surveiller, alerter, réagir.
---

# Étape 6 · Production (surveillance continue)  ·  C7

- C'est quoi : surveiller l'application en fonctionnement pour repérer une attaque ou une nouvelle faille
- Logs et alertes : connexions échouées, refus d'accès, rafales de requêtes sur l'API B
- Revue des accès : vérification régulière des droits (comptes admin, rôles devenus inutiles)
- Nouvelles failles : la veille (slide 20) déclenche un ticket avec son délai de correction
- Retour d'expérience : chaque incident devient une règle ou un test ajouté au pipeline
- SecureDev : surveillance continue demandée sur le flux C ↔ API B (annexe 3)

## Notes oral

- Les logs viennent de la règle Erreurs & journalisation (slide 10) : sans eux, rien à surveiller.
- Exemple d'alerte : 200 refus d'accès en 1 minute sur l'API B → tentative d'IDOR ou de force brute.
- La revue des accès répond aussi à la faille « droits trop larges » : les droits dérivent avec le temps.
- La boucle est fermée : ce qu'on apprend en production revient dans le référentiel et dans le pipeline.
