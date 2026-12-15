---
type: content
section: Partie 4 · Veille — 4/5
footer: Une veille non filtrée noie l'équipe : on ne garde que ce qui touche A, B et C.
---

# Filtrer : ne garder que ce qui concerne SecureDev  ·  C8

- C'est quoi : trier les alertes pour ne garder que celles qui touchent les applications A, B et C
- Comment : comparer chaque alerte à l'inventaire des composants (SBOM, slide 16)
- Pourquoi : des centaines de CVE sont publiées chaque jour ; sans tri, l'équipe finit par tout ignorer
- Priorité : gravité (CVSS) · faille déjà exploitée (KEV) · application exposée (A et B avant C)
- Exemple : bibliothèque absente du SBOM → ignorée · présente dans l'API B → traitée

## Notes oral

- C'est ici que la cartographie (annexe 3) sert à la veille : elle dit ce qui compte pour SecureDev.
- Le SBOM produit au build (slide 16) rend le tri automatique : plus besoin de chercher à la main.
- API B en premier : exposée aux clients externes et point central des flux (slide 3).
