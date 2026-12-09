# Fiche C11 — Adapter la formation au handicap (RGAA)

> **Compétence officielle (RNCP37173BC02) :** *« Utiliser le référentiel général d'amélioration de l'accessibilité (RGAA), afin d'adapter la formation interne de la sécurité aux personnes handicapées. »*
>
> **Note :** Compétence **absente des modules de cours**, souvent oubliée par les candidats et **très rentable** à maîtriser pour le jury (elle est évaluée explicitement dans BC02).

---

## 1. Qu'est-ce que le RGAA ?

- **RGAA** : **Référentiel Général d'Amélioration de l'Accessibilité** (version en vigueur : **RGAA 4.1**, **106 critères** répartis en **13 thématiques** : images, cadres, couleurs, multimédia, tableaux, liens, scripts, éléments obligatoires, structuration de l'information, présentation, formulaires, navigation, consultation).
- Il traduit en France la norme internationale **WCAG 2.1** (niveau AA) du W3C.
- **Cadre légal** : loi du 11 février 2005 (art. 47) — obligatoire pour les services publics et les entreprises privées réalisant plus de 250 M€ de CA en France, et **bonne pratique d'inclusion** pour toute formation interne (obligation d'aménagement raisonnable pour les salariés en situation de handicap).

### Les 4 principes fondamentaux (POUR / WCAG)
1. **Perceptible** : l'information peut être perçue par tous les sens (alternatives textuelles, sous-titres, contrastes).
2. **Utilisable** : l'interface et les supports sont navigables (clavier, temps suffisant, pas de piège).
3. **Compréhensible** : contenu lisible, structure claire, comportement prévisible.
4. **Robuste** : compatible avec les technologies d'assistance (lecteurs d'écran comme NVDA, JAWS, VoiceOver).

---

## 2. Adaptations concrètes d'une formation cybersécurité selon le RGAA

Ne pas rester théorique : décliner **par type de support** utilisé dans les ateliers Security by Design (C10) :

| Support de formation | Critères RGAA appliqués | Actions concrètes |
|---|---|---|
| **Slides & PDF (supports de cours)** | Couleurs, images, structuration | • Contraste texte/fond suffisant (ratio ≥ 4,5:1 pour le texte normal, ≥ 3:1 pour le grand texte)<br>• **Ne jamais transmettre d'information uniquement par la couleur** (ex. dans une matrice de risques : ajouter le texte « Critique / Élevé » ou une icône en plus du rouge/orange)<br>• **Texte alternatif (`alt`)** sur tous les schémas d'architecture et captures d'écran<br>• Hiérarchie de titres réelle (`H1 → H2 → H3`), police sans-serif lisible, **PDF balisé** (accessible aux lecteurs d'écran) |
| **Vidéos / e-learning / replays** | Multimédia | • **Sous-titres synchronisés** (handicap auditif)<br>• **Transcription textuelle** complète téléchargeable<br>• **Audiodescription** ou description orale systématique de ce qui est montré à l'écran lors des démos |
| **Plateforme LMS & Quiz** | Navigation, formulaires, scripts | • **Navigation 100 % au clavier** (tabulation logique, focus visible)<br>• Étiquettes (`<label>`) liées aux champs de formulaire, messages d'erreur explicites<br>• **Pas de limite de temps stricte** (ou possibilité de temps majoré) |
| **Ateliers pratiques / Labs (Burp, Juice Shop, code)** | Utilisable, robuste | • Privilégier des outils en ligne de commande ou des interfaces compatibles lecteur d'écran ; proposer un **binômage (*pair programming*)** si un outil graphique est peu accessible<br>• Fournir les **énoncés et extraits de code en texte brut / Markdown** (jamais uniquement en capture d'écran !)<br>• En présentiel : salle accessible PMR, pauses régulières, option distanciel |

---

## 3. Démarche organisationnelle (avant, pendant, après)

1. **En amont (lien C9)** : inclure dans le questionnaire d'inscription une question simple et bienveillante sur les **besoins d'aménagements spécifiques**, en coordination avec le **référent handicap** de l'entreprise (ou les RH / médecine du travail).
2. **Conception** : vérifier les supports avec des outils gratuits avant diffusion (**Contrast Checker**, vérificateur d'accessibilité Word/PowerPoint/PDF, **WAVE / Axe DevTools** pour le portail de formation).
3. **Évaluation** : recueillir le retour des participants sur l'accessibilité dans le questionnaire de satisfaction (Kirkpatrick niveau 1) et corriger les supports.

---

## 4. Phrase clé à placer devant le jury

> *« L'accessibilité RGAA ne concerne pas uniquement le handicap visible : structurer les documents, éviter le code en capture d'écran, sous-titrer les vidéos et ne pas coder les criticités uniquement par la couleur rend la formation plus claire et exploitable pour **tous** les développeurs. »*
