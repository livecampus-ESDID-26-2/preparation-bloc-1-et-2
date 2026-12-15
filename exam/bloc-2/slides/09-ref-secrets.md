---
type: content
section: Partie 3 · Référentiel — règle 4/6
footer: Un secret commité est un secret publié : coffre-fort + détection automatique.
---

# Gestion des secrets  ·  C7

- SecureDev : règle préventive — l'audit ne cite pas de fuite, mais aucun test automatisé ne la détecterait
- Vérifié par : hook pre-commit Gitleaks sur chaque poste · scan du dépôt en CI

| Interdit | Obligatoire |
|---|---|
| Mot de passe ou clé d'API dans le code ou dans Git | Coffre-fort (Vault) ou secrets du pipeline CI |
| Même secret en dev, préprod et prod | Un secret par environnement · rotation régulière |
| Secret envoyé par mail ou messagerie | Accès nominatif au coffre, tracé |
| Secret, fichier .env ou données clients envoyés à un assistant IA (ChatGPT, Copilot, agents de code) | Fichiers sensibles exclus de l'IA · données fictives ou anonymisées · uniquement les outils IA validés par SecureDev |

## Notes oral

- Être honnête : l'audit ne relève pas de fuite de secret. C'est une règle de prévention liée à la faille « pas de tests automatisés ».
- Un secret poussé dans Git reste dans l'historique même après suppression : il faut le révoquer et le changer.
- Gitleaks bloque le commit avant que le secret ne quitte le poste du développeur.
- Assistants IA : ce qu'on leur envoie part sur les serveurs d'un fournisseur externe ; il peut être conservé, journalisé, voire servir à entraîner le modèle.
- Un agent de code lit tout seul les fichiers du projet : il faut exclure les .env et les clés (.cursorignore, exclusions Copilot), sinon il peut les envoyer sans qu'on le voie.
- Données clients de l'API B envoyées à une IA = transfert de données personnelles à un tiers : RGPD (contrat de sous-traitance, parfois transfert hors UE).
- Un secret envoyé par erreur à une IA est traité comme une fuite : révocation et rotation immédiates.
