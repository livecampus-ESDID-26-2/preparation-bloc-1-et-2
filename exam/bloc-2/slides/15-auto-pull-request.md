---
type: content
section: Partie 3 · Automatisation — étape 2/6
footer: Aucun code ne fusionne sans revue humaine + analyse automatique du code et des dépendances.
---

# Étape 2 · Pull Request  ·  C7

- C'est quoi : la demande de fusion d'une branche ; la CI lance les analyses automatiquement
- SAST : lit le code source sans l'exécuter → SQLi, XSS, secrets (Semgrep, SonarQube)
- SCA : vérifie les bibliothèques utilisées → failles connues (npm audit, composer audit, Dependabot)
- Revue humaine : 1 relecteur minimum + check-list sécurité (validation, accès, erreurs)
- Si ça échoue : fusion bloquée tant qu'une faille Critique ou Haute reste ouverte
- SecureDev : SonarQube est déjà connu des 25 intermédiaires → on le branche en contrôle bloquant

## Notes oral

- SAST = Static Application Security Testing ; SCA = Software Composition Analysis.
- C'est l'étape qui aurait arrêté la SQLi de l'audit : la concaténation SQL est un motif que le SAST repère.
- La check-list reprend les 6 règles du référentiel (slides 6 à 11).
- Le code généré par une IA passe exactement la même revue et les mêmes analyses : l'outil qui l'a écrit ne change rien.
- Le résultat s'affiche dans la Pull Request : le développeur voit la ligne fautive et la correction proposée.
