---
type: content
section: Partie 3 · Automatisation — étape 1/6
footer: Le premier contrôle a lieu sur le poste du développeur, avant que le code ne quitte sa machine.
---

# Étape 1 · Local (pre-commit)  ·  C7

- C'est quoi : un script lancé automatiquement à chaque commit, sur le poste du développeur
- Outils : Gitleaks (secrets) · linters de sécurité (ESLint security, PHPStan…)
- Ce que ça détecte : mot de passe ou clé d'API dans le code · fonctions dangereuses évidentes
- Si ça échoue : le commit est refusé ; le développeur corrige tout de suite, en quelques secondes
- SecureDev : première réponse à « pas de tests auto » · applique la règle Secrets (slide 9)

## Notes oral

- Shift left : plus une faille est trouvée tôt, moins elle coûte à corriger.
- Le hook est installé automatiquement avec le modèle de projet : personne n'a à y penser.
- Un développeur peut le contourner (--no-verify) : c'est pour ça que la CI refait le scan à l'étape 2.
