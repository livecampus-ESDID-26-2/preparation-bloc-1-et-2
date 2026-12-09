# SOURCE 05 — Cours de référence : Analyse de risques EBIOS RM (Cas MetalTech Solutions)

---

# Cours de référence 02 — Analyse de risques EBIOS RM (Cas MetalTech Solutions)

> Cours complet intégré au dossier de préparation (autonome le jour J) : étude de cas MetalTech et ateliers EBIOS RM 1 à 4 (cadrage, socle, sources de risque, scénarios stratégiques et opérationnels).

---

# Risques et menaces d'un SI

## Chapitre 1 – Étude de cas EBIOS RM : MetalTech Solutions

> *« La précision française pour l'industrie mondiale »*

### A – Le contexte de la mission

- **Le contexte :** usine de transformation d'acier avec une ligne de production pilotée par des automates industriels (OT).
- **La mission :** le Directeur de Production a peur d'un **sabotage** qui bloquerait les machines ou d'un **ransomware** qui paralyserait les expéditions.

### B – Identité de l'organisation

- **Dénomination sociale :** MetalTech Solutions SA
- **SIRET :** 362 521 448 00054
- **Siège social & usine :** 14 Avenue des Industries, 67500 Haguenau (Bas-Rhin)
- **Statut :** Entreprise de Taille Intermédiaire (ETI) familiale
- **Chiffre d'affaires (2024) :** 82 M€
- **Effectif :** 280 salariés
  - 220 ouvriers et techniciens de maintenance (travail en 3×8) ;
  - 40 ingénieurs en Bureau d'Études et Qualité ;
  - 20 personnels administratifs et direction.

### C – Gouvernance et profil du dirigeant

- **Nom :** Jean-Pierre Dubosc.
- **Profil :** 60 ans, pur produit de l'industrie. Il a racheté l'usine il y a 20 ans. Il est pragmatique : pour lui, un ordinateur est un outil comme un tournevis.
- **Vision :** *« La cybersécurité, c'est pour les banques. Ici, on fait de l'acier. Tant que les machines tournent, je suis content. »*
- **Sensibilité cyber :** très faible. Il voit l'informatique comme un centre de coût et refuse de changer les vieux équipements de production car *« ils fonctionnent très bien depuis 15 ans »*.

### D – Missions et valeurs métiers (Atelier 1)

- **Activité principale :** usinage de haute précision et traitement thermique de pièces critiques pour l'aéronautique (trains d'atterrissage) et le ferroviaire (axes de roues TGV).
- **Partenaires clients :** Alstom, Airbus, SNCF, Dassault Aviation.

Valeurs métiers clés :

1. **La ligne de production (disponibilité)** : les 4 bras robotisés et les 2 presses à 1 M€ l'unité.
2. **Les plans de fabrication CAO/DAO (intégrité / confidentialité)** : les fichiers numériques qui définissent la forme et la résistance des pièces.
3. **Le système de livraison / logistique** : le logiciel qui gère l'expédition des pièces vers les clients « Just-in-Time ».

### E – Écosystème et dépendances (Atelier 3)

- **Maintenance industrielle :** Schneider Electric et Fanuc (robots) ont des **accès distants permanents** via des boîtiers 4G/VPN pour intervenir sur les pannes.
- **Fournisseur stratégique :** ArcelorMittal pour l'acier spécial. Si la commande d'acier est piratée, l'usine s'arrête faute de matière première.
- **Transport :** FedEx et transporteurs spécialisés, connectés au système de MetalTech pour le suivi des colis.

### F – Infrastructure et socle technique (Atelier 2)

#### L'architecture réseau

- **Topologie :** réseau en étoile simplifié. Le cœur de réseau est un vieux commutateur (switch) situé dans une **armoire non verrouillée** dans l'atelier.
- **Segmentation :** nulle. Les PC des comptables, le Wi-Fi de la salle de pause et les automates qui pilotent les bras robotisés Fanuc sont sur le **même réseau local (VLAN unique)**.
- **Accès Internet :** une seule box fibre professionnelle. Le pare-feu est celui par défaut de la box, **sans filtrage de sortie**.

#### Le parc informatique (IT – bureau)

- **Postes de travail :** 60 PC sous Windows 10. La plupart des utilisateurs sont « utilisateurs standards », mais les 3 membres de la famille Dubosc sont **administrateurs locaux**.
- **Mises à jour :** automatiques mais souvent **repoussées** par les utilisateurs pour « ne pas redémarrer pendant un devis ».
- **Antivirus :** une version « Grand Public » de McAfee, installée il y a 3 ans. Les licences ne sont plus à jour sur **30 % du parc**.

#### Le parc industriel (OT – usine)

- **Consoles de pilotage :** 5 stations sous **Windows XP SP3**.
  - *Pourquoi ?* Elles pilotent des découpeuses laser via un port série et un logiciel propriétaire qui ne fonctionne sur aucune version plus récente de Windows.
  - *Sécurité :* aucun antivirus (trop gourmand pour ces vieux PC), aucun mot de passe de session.
- **Automates (PLC) :** Siemens S7-1200. Ils communiquent **en clair** (protocole non chiffré). N'importe quel appareil du réseau peut envoyer une commande « STOP » à un automate.

#### Identité et accès

- **Mots de passe :** aucune politique de complexité. Le mot de passe de session de Jean-Pierre Dubosc est le nom de son chien.
- **Accès distants :** les techniciens de Schneider Electric utilisent **TeamViewer** installé sur un PC de l'atelier allumé 24 h/24. L'identifiant et le code sont écrits sur un **Post-it collé à l'écran**.

#### Sauvegardes et continuité

- **Stratégie :** un disque dur USB externe branché sur le serveur de fichiers (CAO).
- **Fréquence :** une sauvegarde tous les vendredis soir, lancée **manuellement** par la secrétaire si elle y pense.
- **Le danger :** le disque reste **branché en permanence** (vulnérable aux ransomwares qui chiffrent aussi les lecteurs externes).

### G – Les « bruits » et tensions (contexte réaliste)

- **Social :** le syndicat s'oppose à l'installation de caméras de surveillance dans l'atelier.
- **Pression client :** Alstom impose désormais un **audit de cybersécurité** à tous ses fournisseurs, sous peine de rompre les contrats d'ici 1 an. Jean-Pierre est en panique.
- **Incident passé :** l'an dernier, une clé USB infectée (ramenée par un technicien de maintenance externe) a fait redémarrer intempestivement la ligne de production pendant 2 heures.

---

# Risques et menaces d'un SI

## Chapitre 2 – Atelier 1 : Cadrage et socle de sécurité

**Objectif :** définir ce que l'on protège, pourquoi on le protège, jusqu'où va l'étude, et dresser l'état des lieux.

### A – Consignes (atelier 1a)

Vous intervenez en tant qu'experts en cybersécurité industrielle (OT) pour Jean-Pierre Dubosc. Il est sceptique : vous devez lui prouver que la cyber peut arrêter ses machines ou tuer ses contrats.

1. **Définir le périmètre :** que doit-on auditer ? (ex. : les automates, les plans, les PC de bureau).
2. **Identifier les valeurs métiers (VM) :** quels sont les 3 « trésors » de MetalTech ?
3. **Identifier les événements redoutés (ER) :** que se passe-t-il si un pirate touche aux machines ou aux plans ?
4. **Évaluer la gravité :** coter l'impact (1 à 4) en pensant aux pénalités financières et à la sécurité physique.

#### Support de travail

| Valeur Métier (VM) | Événement Redouté (ER) | Impact (1-4) | Justification de l'impact |
|---|---|---|---|
| VM 1 : | | | |
| VM 2 : | | | |
| VM 3 : | | | |

### B – Consignes (atelier 1b) : le socle de sécurité

> *« Chez MetalTech, l'informatique est vue comme un outil de maintenance, au même titre qu'une clé à molette. Votre mission est d'évaluer si les fondations numériques de l'usine peuvent résister à une attaque informatique de base. Attention, Jean-Pierre Dubosc n'aime pas qu'on lui dise quoi faire. »*

Évaluer 4 mesures d'hygiène de l'ANSSI avec un score de **0 à 3** et des **preuves techniques** tirées du cas.

| Mesure d'hygiène (ANSSI) | Score (0 à 3) | État des lieux (preuves techniques) |
|---|---|---|
| 1. Authentification | | |
| 2. MCO | | |
| 3. Sauvegardes | | |
| 4. Accès privilégiés | | |

### C – Notions clés

- **Valeur métier (VM) :** ce que l'organisation produit ou détient et dont la perte la met en danger (processus, information, savoir-faire).
- **Événement redouté (ER) :** atteinte à une valeur métier (disponibilité, intégrité, confidentialité) et ses conséquences.
- **Gravité (1 à 4) :** niveau d'impact de l'ER sur l'organisation (finances, contrats, image, sécurité des personnes).
- **Socle de sécurité :** niveau d'application des règles d'hygiène de base. Les faiblesses relevées ici serviront de justification aux scénarios des ateliers 3 et 4.
- **MCO (Maintien en condition opérationnelle) :** mises à jour, antivirus, entretien du parc.

---

# Risques et menaces d'un SI

## Chapitre 3 – Atelier 2 : Sources de risque

**Objectif :** comprendre que la cyberattaque n'est qu'un **moyen** au service d'un **but** (objectif visé, OV) poursuivi par un **acteur** (source de risque, SR). Démasquer les prédateurs qui gravitent autour de l'usine et comprendre ce qu'ils cherchent à saboter ou à voler.

### A – Le contexte

> *« Personne ne s'intéresse à mes vieilles machines ! »*

Votre mission est d'ouvrir les yeux du dirigeant. MetalTech fabrique des pièces critiques pour Airbus et Alstom. Ce ne sont pas les machines que les attaquants visent, mais **ce qu'elles produisent** et **les plans qu'elles utilisent**.

Identifiez les **3 couples Source de Risque (SR) / Objectif Visé (OV)** les plus critiques.

### B – Le catalogue des sources de risque

| Type (SR) | Profil type |
|---|---|
| L'Opportuniste | Cyber-criminel de masse |
| L'Espion | Concurrent ou État étranger |
| Le Vengeur | Employé ou ex-employé mécontent |
| L'Idéologue | Hacktiviste / Militant |

### C – Échelle de motivation

Elle mesure l'acharnement de l'attaquant pour atteindre son objectif.

| Niveau | Intensité | Description |
|---|---|---|
| 1 | Faible | L'attaquant agit par curiosité ou opportunisme. S'il rencontre une résistance, il abandonne. |
| 2 | Modérée | Il y a un intérêt (financier, ego). L'attaquant est prêt à passer quelques jours sur la cible. |
| 3 | Forte | L'intérêt est stratégique (gain financier important, avantage concurrentiel). Il est persévérant. |
| 4 | Très forte | Enjeu vital, idéologique ou étatique. L'attaquant ne s'arrêtera pas avant d'avoir réussi. |

### D – Échelle de ressources

Elle mesure les moyens (techniques, financiers, humains) dont dispose l'attaquant.

| Niveau | Capacité | Moyens correspondants |
|---|---|---|
| 1 | Individu | Un amateur utilisant des outils gratuits et publics (Script Kiddie). |
| 2 | Petit groupe | Compétences techniques réelles, quelques moyens financiers, temps limité. |
| 3 | Organisation | Groupe cybercriminel structuré ou entreprise concurrente. Gros moyens techniques. |
| 4 | État / Nation | Moyens illimités, accès à des failles inconnues (0-day), armée de hackers. |

### E – Le livrable

| Source de Risque (SR) | Objectif Visé (OV) | Motivation | Ressources | Justification |
|---|---|---|---|---|
| Suspect 1 : | | | | |
| Suspect 2 : | | | | |
| Suspect 3 : | | | | |

---

# Risques et menaces d'un SI

## Chapitre 4 – Atelier 3 : Les scénarios stratégiques

**Objectif :** raconter l'histoire d'une cyberattaque réussie contre l'organisation en suivant scrupuleusement la structure ci-dessous.

> *« Vous avez 30 minutes pour écrire le scénario de braquage de votre propre entreprise. Si vous ne pouvez pas justifier chaque étape par une faille que vous avez notée dans l'Atelier 2, c'est que votre braquage est impossible. Soyez réalistes, soyez impitoyables. »*

### A – Carte d'identité du scénario

- **Titre du scénario :** un nom évocateur pour l'attaque.
- **Source de risque (SR) :** l'attaquant identifié à l'Atelier 2.
- **Objectif visé (OV) :** l'impact final recherché.

### B – Le chemin d'attaque (le récit)

Décrire la progression de l'attaquant en 3 étapes clés :

- **L'Entrée (vecteur) :** comment l'attaquant fait-il son premier pas dans l'entreprise ou son écosystème ?
- **Le Chemin (propagation) :** comment navigue-t-il à l'intérieur pour atteindre sa cible ?
- **L'Impact (finalité) :** que fait-il concrètement pour remplir son objectif ?

### C – Pourquoi cette structure est-elle pédagogique ?

- Le **titre** et la **SR** fixent le contexte stratégique (on sait qui joue).
- **Entrée / Chemin / Impact** décomposent la cinématique (c'est le « film » de l'attaque).
- La **justification par le socle** force à faire le lien avec les travaux précédents.

### D – Justification par le socle

Pour chaque étape, expliquer quelle faille de l'Atelier 1b permet à l'action de réussir.

| Étapes | Description de l'action | Justification par le socle |
|---|---|---|
| L'Entrée | | |
| Le Chemin | | |
| L'Impact | | |

---

# Risques et menaces d'un SI

## Chapitre 5 – Atelier 4 : Les scénarios opérationnels

**Objectif :** transformer le chemin d'attaque en une suite de tâches techniques. C'est le moment de devenir très concret.

> *« Maintenant que vous avez votre histoire (stratégique), vous allez devenir les "mains" du pirate. Pour chaque étape de votre récit, vous devez lister les outils et les failles techniques précises. Si vous dites "il vole le mot de passe", je veux savoir s'il utilise un faux site (phishing), s'il l'a trouvé sur un Post-it, ou s'il a craqué une base de données non chiffrée. »*

### A – Pourquoi cet atelier ?

- **Démystifier l'attaque :** une cyberattaque n'est pas « magique », c'est une suite d'étapes logiques.
- **Vérifier la faisabilité :** prouver que l'attaque imaginée en stratégie est réellement possible techniquement.
- **Préparer le plan de défense (Atelier 5) :** identifier précisément où placer les verrous (on ne peut pas soigner une maladie si on ne sait pas exactement comment le virus se propage).

### B – Le tableau des événements élémentaires (EE)

Découper le scénario stratégique en étapes techniques :

- **Quoi ?** L'action technique.
- **Où ?** L'actif support : un PC, un serveur, une clé USB, un utilisateur.
- **Comment ?** Le mode opératoire ou l'outil utilisé.
- **Par où ?** La vulnérabilité du socle exploitée.

#### Pourquoi cette structure ?

- **Le code EE** (EE.1, EE.2…) permet de numéroter et de suivre l'attaque chronologiquement.
- **L'actif support** oblige à identifier quel objet est attaqué (on n'attaque pas « la mairie », on attaque « le serveur de la mairie »).
- **Le mode opératoire** : c'est ici que se fait la recherche sur le « hacking » (phishing, brute force, déni de service, etc.).
- **Le lien avec l'Atelier 1b** est la clé de voûte. Si les sauvegardes ont obtenu 3/3 (très satisfaisant) à l'Atelier 1b, l'impact final ne peut pas être la perte définitive des données : il faut trouver une autre fin (ex. : la fuite de données).

### C – Les 4 étapes du scénario opérationnel

#### Étape 1 / CONNAÎTRE : l'accès initial (l'entrée)

- **Objectif :** comment l'attaquant met-il le premier pied dans l'organisation ?
- **Questions :** par un mail (phishing) ? Une clé USB ? Un accès distant (VPN, TeamViewer) ? Le Wi-Fi ?
- **Justification :** quelle barrière du socle a cédé ? (ex. : manque de sensibilisation, absence de double authentification).

#### Étape 2 / RENTRER : la reconnaissance et la latéralisation (le chemin)

- **Objectif :** une fois à l'intérieur, comment l'attaquant trouve-t-il les cibles intéressantes ?
- **Questions :** quels outils pour scanner le réseau ? Comment passe-t-il d'un ordinateur d'employé au serveur principal ?
- **Justification :** pourquoi a-t-il pu circuler librement ? (ex. : absence de segmentation réseau, droits administrateurs trop larges).

#### Étape 3 / TROUVER : l'élévation de privilèges (le passe-partout)

- **Objectif :** comment l'attaquant obtient-il les pleins pouvoirs (droits « Admin ») ?
- **Questions :** a-t-il volé un mot de passe stocké en clair ? Exploité une faille de mise à jour sur un vieux serveur ?
- **Justification :** quelle négligence a permis cela ? (ex. : mots de passe par défaut, serveurs non patchés depuis 2 ans).

#### Étape 4 / EXPLOITER : l'action finale (l'impact)

- **Objectif :** l'attaquant réalise son but ultime.
- **Questions :** chiffre-t-il les données (ransomware) ? Les copie-t-il discrètement (exfiltration) ? Détruit-il les sauvegardes ?
- **Justification :** pourquoi rien ne l'a arrêté à la fin ? (ex. : pas de détection de fuite de données, sauvegardes branchées en permanence).

### D – Le livrable

| Code EE | Étape opérationnelle | Actif support visé | Mode opératoire | Vulnérabilité du socle |
|---|---|---|---|---|
| EE.1 | Accès initial | | | |
| EE.2 | Élévation de privilèges | | | |
| EE.3 | Propagation | | | |
| EE.4 | Action finale | | | |
