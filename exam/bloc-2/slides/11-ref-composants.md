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
| Accepter tel quel le code ou une bibliothèque proposés par une IA | Relire et tester le code IA comme tout code · vérifier que le paquet existe et qu'il est fiable |

## Notes oral

- Le libellé de C7 cite « framework, composants » : cette slide y répond directement.
- SCA = analyse des dépendances ; elle signale les bibliothèques avec une CVE connue.
- SBOM = la liste de tous les composants : quand une faille sort, on sait en quelques minutes si on est touché.
- OWASP Top 10:2025 : A03 Software Supply Chain Failures.
- Code généré par IA : il peut contenir une SQLi ou un contrôle d'accès oublié ; il passe la même revue et les mêmes tests que le reste.
- « Slopsquatting » : une IA invente parfois un nom de bibliothèque qui n'existe pas ; des attaquants publient ensuite un paquet piégé sous ce nom. D'où la vérification avant l'ajout.
