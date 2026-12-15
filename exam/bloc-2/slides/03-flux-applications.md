---
type: content
section: Partie 1 · Cartographie (Annexe 3)
footer: L'API B est le point central — une faille sur B expose les données de A et de C.
---

# Flux entre les applications

![Schéma des flux applicatifs SecureDev : App A et App C échangent avec l'API B](../contenu/schema-flux-applications.png)

- Priorité : sécuriser l'API B en premier (SQLi + contrôle d'accès), puis MFA sur A et tests auto sur C

## Notes oral

- Ce schéma reprend l'annexe 3 : 3 applications, 2 flux, tous les deux vers l'API B.
- L'API B est exposée aux clients externes ET reçoit les flux de A et de C : c'est le composant le plus exposé.
- Chaque application porte une faille de l'audit (cadres rouges) ; chaque flux porte le contrôle recommandé (texte vert).
- Les cadres indiquent « Faille audit » en toutes lettres : l'information ne passe pas seulement par la couleur (cohérent avec le RGAA, slide 34).
