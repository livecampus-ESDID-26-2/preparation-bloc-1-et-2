# Fiche Transverse BC01 — EBIOS Risk Manager (Les 5 ateliers)

> **Sources de cours utilisées :** `12-cours-de-reference/02-ebios-rm-metaltech.md` (cas **MetalTech Solutions**, ateliers 1 à 4).  
> **Complément hors cours :** Atelier 5 (Traitement du risque), absent du module mais indispensable pour la compétence C4 et la CSPN.

---

## Pourquoi EBIOS RM est au cœur du BC01

L'épreuve du BC01 porte sur une organisation qui prépare une **certification CSPN de l'ANSSI** en s'appuyant sur une **méthodologie d'analyse de risque**. En France, **EBIOS Risk Manager** (publiée par l'ANSSI) est la méthode de référence. Elle sert directement à alimenter la **cible de sécurité** de la CSPN (biens sensibles, menaces, hypothèses, objectifs de sécurité).

---

## Vue d'ensemble des 5 ateliers

| Atelier | Nom | Question posée | Livrables clés |
|---|---|---|---|
| **1** | Cadrage et socle de sécurité | Que protège-t-on et sur quelles bases ? | Périmètre, **Valeurs Métier (VM)**, **Biens Supports (BS)**, **Événements Redoutés (ER)** + Gravité (1–4), **Socle de sécurité** (écarts ANSSI) |
| **2** | Sources de risque | Qui peut nous attaquer et dans quel but ? | Couples **Source de Risque (SR) / Objectif Visé (OV)** cotés en Motivation (1–4) et Ressources (1–4) |
| **3** | Scénarios stratégiques | Par quel chemin de haut niveau passent-ils ? | Cartographie de l'écosystème, **chemins d'attaque** (*Entrée → Chemin → Impact*) justifiés par le socle |
| **4** | Scénarios opérationnels | Concrètement, comment font-ils techniquement ? | **Événements élémentaires (EE)** en 4 phases (*Connaître → Rentrer → Trouver → Exploiter*), actifs supports, modes opératoires, vraisemblance (1–4) |
| **5** | Traitement du risque | Comment réduire les risques à un niveau acceptable ? | **Matrice des risques** (Gravité × Vraisemblance), **plan de traitement** (mesures techniques + organisationnelles), **risques résiduels** acceptés |

---

## Détail des ateliers (vocabulaire et grilles du cours)

### Atelier 1 — Cadrage et socle de sécurité
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 1))*

- **Valeur Métier (VM)** : ce que l'organisation produit ou détient et dont la perte la met en danger (processus, information, savoir-faire). *Ex. MetalTech : ligne de production, plans CAO/DAO, système logistique.*
- **Bien Support (BS)** : composant technique ou organisationnel sur lequel repose la VM (serveur, application, base de données, API, automate).
- **Événement Redouté (ER)** : atteinte à une VM sur les critères **DICT** (Disponibilité, Intégrité, Confidentialité, Traçabilité) et ses conséquences métier.
- **Échelle de gravité (1 à 4)** :
  - **1 (Négligeable)** : impact mineur, absorbable sans perturbation notable.
  - **2 (Limitée)** : perturbation locale, coût maîtrisable, pas d'atteinte durable.
  - **3 (Importante)** : forte perturbation métier, pénalités financières, atteinte à l'image ou non-conformité réglementaire.
  - **4 (Critique)** : menace la survie de l'organisation, arrêt prolongé, sécurité des personnes en jeu, perte de clients majeurs.
- **Socle de sécurité (Atelier 1b)** : évaluation de l'application des règles d'hygiène de base (ex. Guide d'hygiène ANSSI : authentification, MCO, sauvegardes, accès privilégiés) notée de **0 à 3** avec **preuves techniques**. Les faiblesses du socle justifient obligatoirement les attaques des ateliers 3 et 4.

### Atelier 2 — Sources de risque
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 2))*

Catalogue des 4 profils types vus en cours :
- **L'Opportuniste** : cybercriminel de masse (ransomware, vol de données pour revente).
- **L'Espion** : concurrent ou État étranger (vol de propriété intellectuelle, plans, secrets).
- **Le Vengeur** : employé ou ex-employé mécontent (sabotage, fuite interne).
- **L'Idéologue** : hacktiviste / militant (défiguration, déni de service, atteinte à l'image).

**Échelles de cotation (1 à 4) :**
- **Motivation** : 1 Faible (abandonne au premier obstacle) · 2 Modérée (quelques jours) · 3 Forte (intérêt stratégique, persévérant) · 4 Très forte (enjeu vital/étatique, ne s'arrête pas).
- **Ressources** : 1 Individu (script kiddie) · 2 Petit groupe · 3 Organisation (groupe cybercriminel / concurrent) · 4 État / Nation (0-day, moyens illimités).

### Atelier 3 — Scénarios stratégiques
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 3))*

On raconte le « film » de l'attaque en **3 temps**, en s'appuyant sur l'écosystème (prestataires, fournisseurs, partenaires) :
1. **L'Entrée (vecteur)** : comment l'attaquant fait son premier pas dans l'organisation ou son écosystème.
2. **Le Chemin (propagation)** : comment il progresse jusqu'à la cible.
3. **L'Impact (finalité)** : ce qu'il fait concrètement pour atteindre son OV.

**Règle d'or :** chaque étape doit être **justifiée par une faille relevée dans le socle** (Atelier 1b).

### Atelier 4 — Scénarios opérationnels
*(Source : `12-cours-de-reference/02-ebios-rm-metaltech.md` (Atelier 4))*

On découpe le scénario stratégique en **Événements Élémentaires (EE.1, EE.2…)** selon les **4 étapes** :
1. **CONNAÎTRE (Accès initial)** : phishing, faille web exposée, accès distant non sécurisé, clé USB.
2. **RENTRER (Reconnaissance & latéralisation)** : scan réseau, pivot entre machines, absence de segmentation.
3. **TROUVER (Élévation de privilèges)** : vol de mot de passe en clair, composant obsolète non patché, droits excessifs.
4. **EXPLOITER (Action finale)** : chiffrement (ransomware), exfiltration de base de données, sabotage.

On cote ensuite la **vraisemblance (1 à 4)** : 1 Minimale · 2 Significative · 3 Élevée · 4 Maximale.

### Atelier 5 — Traitement du risque *(complément)*

1. **Cartographier les risques** dans une matrice **Gravité (1–4) × Vraisemblance (1–4)**.
2. **Choisir une stratégie** par risque : **Réduire** (mesures), **Éviter** (supprimer l'activité/exposition), **Transférer** (assurance, sous-traitance), **Accepter** (risque résiduel formalisé par la direction).
3. **Construire le PACS** (Plan d'Amélioration Continue de la Sécurité) : mesures techniques + organisationnelles, responsables, délais, indicateurs.
4. **Réévaluer le risque résiduel** après mesures.

---

## Rappel express pour l'oral

- **Pourquoi EBIOS RM plutôt qu'ISO 27005 ?** EBIOS RM est la méthode officielle de l'ANSSI, centrée sur les **attaquants et l'écosystème**, parfaitement compatible avec **ISO 27005** (qui est un cadre générique, sans ateliers imposés) et idéale pour préparer une **CSPN**.
- **Erreur à éviter :** ne pas confondre **valeur métier** (ex. données clients, facturation) et **bien support** (ex. serveur PostgreSQL, API REST).
