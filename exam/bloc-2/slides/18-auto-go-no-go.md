---
type: content
section: Partie 3 · Automatisation — étape 5/6
footer: Une règle simple : aucune faille Critique ou Haute ouverte ne part en production.
---

# Étape 5 · Go / No-Go  ·  C7

- C'est quoi : la décision finale avant la mise en production, appuyée sur les résultats des étapes 1 à 4
- Go : aucune faille Critique ou Haute ouverte → déploiement autorisé
- No-Go : au moins une faille Critique ou Haute → on corrige d'abord
- Exception : dérogation signée par le RSSI, 1 mois maximum, avec protection temporaire (slide 4)
- Qui décide : Tech Lead + Security Champion ; le RSSI seulement en cas d'exception
- SecureDev : empêche de remettre en production une SQLi comme celle de l'audit

## Notes oral

- La décision est automatique dans le pipeline : pas de débat à chaque livraison.
- Les failles Moyennes et Faibles ne bloquent pas, mais elles ont leur délai de correction (1 mois pour les moyennes).
- L'exception existe pour ne pas bloquer le métier, mais elle est limitée dans le temps et tracée.
