---
type: content
section: Partie 3 · Automatisation — étape 3/6
footer: On vérifie ce qu'on livre vraiment : l'image complète, pas seulement notre code.
---

# Étape 3 · Build : images & SBOM  ·  C7

- C'est quoi : la construction de l'application en image prête à déployer (conteneur)
- Outils : Trivy (scan de l'image) · génération du SBOM (Trivy ou Syft)
- Ce que ça détecte : failles du système de base et des paquets embarqués · mauvaise configuration
- SBOM : la liste de tous les composants de l'image, archivée à chaque version
- Si ça échoue : l'image n'est pas publiée, donc elle ne peut pas être déployée
- SecureDev : applique la règle Composants (slide 11) · le SBOM sert à filtrer la veille (slide 24)

## Notes oral

- Hypothèse à annoncer : les applications sont déployées en conteneurs. Le sujet ne le précise pas ; sinon on scanne les paquets du serveur.
- Notre code peut être propre et l'image vulnérable (vieille version d'OpenSSL, par exemple).
- Le SBOM répond à la question « sommes-nous touchés ? » en quelques minutes quand une nouvelle CVE sort.
