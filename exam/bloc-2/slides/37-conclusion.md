---
type: content
section: Partie 5 · Conclusion
footer: Corriger les failles + former les 50 développeurs + automatiser = une sécurité durable.
---

# Conclusion & prochaines étapes

- Message : la formation fait vivre la politique ; sans elle, les mêmes failles reviendront au prochain audit

| Quand | Ce qu'on fait | Comment on mesure que ça marche |
|---|---|---|
| Tout de suite | corriger les injections SQL de l'API B + activer le MFA pour les administrateurs | aucune injection SQL au nouveau test · 100 % des admins avec MFA |
| Sous 90 jours | publier le référentiel · ajouter les tests bloquants dans le pipeline · faire le 1er cycle d'ateliers | tous les projets passent par les tests · satisfaction des ateliers ≥ 4/5 |
| Sous 6 mois | un Security Champion actif par équipe · mesurer le niveau de maturité (OWASP SAMM) | moins de failles critiques et élevées · délais de correction respectés · 90 % des pull requests relues avec la checklist sécurité |

## Notes oral

- Finir sur une décision claire pour SecureDev, pas un résumé de toutes les slides.
- Tests bloquants (« gates ») : si un outil trouve une faille critique, le code ne part pas en production (slide 18).
- OWASP SAMM : grille qui note de 0 à 3 la maturité sécurité du développement ; on la mesure au début puis à 6 mois pour prouver le progrès.
- Délai de correction : temps entre la découverte d'une faille et sa correction ; objectifs de la politique (slide 4) : critique 2 jours, élevée 1 semaine, moyenne 1 mois, faible 3 mois.
- Checklist sécurité : liste de points vérifiés à chaque relecture de code (entrées validées, droits vérifiés, pas de secret dans le code).
- Garder 30 s de marge pour « des questions ? ».
- Si question RGAA : renvoyer aux slides 34 et 35 / principes POUR.
