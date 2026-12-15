---
type: content
section: Partie 3 · Référentiel — règle 6/6
footer: Pas de composant non maintenu : chaque bibliothèque est validée puis suivie.
---

# Composants & dépendances · C7

- SecureDev : la veille (slide 20) surveille les failles des composants utilisés par A, B et C
- Vérifié par : SCA en PR (audit des dépendances) · Trivy sur les images · SBOM

| Interdit                                             | Obligatoire                                                    |
| ---------------------------------------------------- | -------------------------------------------------------------- |
| Écrire sa propre crypto ou son propre système d'auth | Frameworks, ORM                                                |
| Ajouter une bibliothèque sans vérification           | Vérifier maintenance, licence et failles connues avant l'ajout |
| Laisser des dépendances obsolètes                    | Mises à jour régulières                                        |

## Notes oral

- Le libellé de C7 cite « framework, composants » : cette slide y répond directement.
- SCA = analyse des dépendances ; elle signale les bibliothèques avec une CVE connue.
- SBOM = la liste de tous les composants : quand une faille sort, on sait en quelques minutes si on est touché.
- OWASP Top 10:2025 : A03 Software Supply Chain Failures.
