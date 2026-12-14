# Sujet 1 | Bloc 1 — Auditer la sécurité des applications d’un système d’information

> Source : [`esdid262bloc1sujet1.pdf`](esdid262bloc1sujet1.pdf) (5 pages)  
> Candidat : **MASIA Antoine**  
> Restitution attendue : **support de présentation orale** (PowerPoint / Google Slides)

---

## Contexte

Le **Ministère de la Justice** souhaite se préparer à la **Certification de Sécurité de Premier Niveau (CSPN)** de l’**ANSSI**, afin de renforcer la sécurisation de ses applications et infrastructures sensibles.

### Périmètre de l’étude

- Applications web internes et publiques
- API pour l’échange d’informations confidentielles entre services
- Bases de données sensibles contenant des informations personnelles et juridiques
- Une infrastructure réseau connectant différents systèmes

---

## Sujet

Produire un **compte rendu sous forme de support de présentation orale**, dont la méthodologie (basée sur la CSPN) permet de :

1. Identifier les vulnérabilités potentielles  
2. Évaluer les risques associés  
3. Proposer des actions correctrices pour assurer la sécurité des SI du Ministère de la Justice  

### Plan recommandé

#### 1. Identification des menaces

Identifier les failles potentielles et les points critiques sur le périmètre.

Questions (non exhaustives) :

- Quels types de failles de sécurité sont les plus probables dans ce contexte ?
- Quels outils et techniques recommanderiez-vous pour chaque type de faille potentielle ?
- Quels outils utiliseriez-vous pour les identifier ?
- Comment prioriseriez-vous les failles identifiées ?
- Éventuellement, quels tests supplémentaires recommanderiez-vous pour valider la sécurité des systèmes critiques ?

#### 2. Analyse des failles de sécurité

Analyser les failles identifiées dans la partie précédente.

Questions (non exhaustives) :

- Quels outils utiliseriez-vous pour l’analyse des vulnérabilités les plus courantes, pour les différentes vulnérabilités précédemment identifiées ?
- De quelle manière analyseriez-vous les points faibles du réseau ?
- Comment les mettriez-vous en place ?

#### 3. Actions correctrices et plan d’amélioration

Proposer un plan d’actions correctrices pour chaque faille, avec recommandations techniques précises (mises à jour, segmentation réseau, politiques d’accès renforcées…) et outils de protection en continu (monitoring…).

Questions (non exhaustives) :

- Quelles solutions apporteriez-vous pour corriger les vulnérabilités du périmètre d’étude ?
- Comment amélioreriez-vous la sécurité des communications entre les systèmes (réseaux et API) ?
- Quelles mesures préventives pourriez-vous proposer pour éviter que ces vulnérabilités réapparaissent ?

#### 4. Rédaction du compte rendu et conclusion

Structurer les réflexions des 3 points précédents en compte rendu, et conclure avec des recommandations stratégiques (standards de sécurité, renforcement des politiques internes…) pour améliorer durablement la posture globale de sécurité.

### Consignes importantes

- Renommer les travaux avec **nom et prénom**
- Les fichiers ne pourront pas être déposés sur la plateforme après le temps imparti

---

## Annexe 1 — Documentation technique & schéma informatique

Fichiers associés :

- Schéma extrait : [`annexe1-schema-reseau.png`](annexe1-schema-reseau.png)
- PDF original : [`esdid262bloc1sujet1.pdf`](esdid262bloc1sujet1.pdf)
- Pages rendues : [`pages/`](pages/)

### Schéma (image officielle)

![Schéma informatique simplifié — Ministère de la Justice](annexe1-schema-reseau.png)

### Lecture du schéma (ce qu’il montre)

Le schéma représente une **passerelle Internet sécurisée** découpée en **3 zones** séparées par **2 pare-feu** :

| Zone | Contenu visible sur le schéma | Rôle |
|---|---|---|
| **Réseau interne** (gauche) | Postes client · Serveurs d’applications · Serveur de messagerie · Routeur | Segment employés / SI interne |
| **Zone accessible depuis Internet (DMZ)** (centre, encadrée « Passerelle Internet sécurisée ») | Switch · Serveurs techniques (DHCP, DNS) · Serveur SMTP · Portail web | Services exposés / intermédiaires |
| **Internet** (droite) | Routeur · Internet (globe) | Extérieur non maîtrisé |

**Flux :** Réseau interne → **Pare-feu** → DMZ → **Pare-feu** → Routeur → Internet.

Points à retenir pour l’audit / EBIOS / CSPN :

- Double cloisonnement (firewall interne + firewall périphérie)
- Présence d’un **portail web** et de services techniques en DMZ (surface d’attaque Internet)
- Le réseau interne héberge postes, applicatifs et messagerie (cible latéralisation si DMZ compromise)
- Les flèches bleues indiquent les sens d’accès / flux entre zones

### Reconstruction Mermaid (équivalent logique)

```mermaid
flowchart LR
  subgraph INT["Réseau interne"]
    PC["Postes client"]
    APP["Serveurs d'applications"]
    MAIL["Serveur de messagerie"]
    R1["Routeur"]
  end

  FW1["Pare-feu interne"]

  subgraph DMZ["Zone accessible depuis Internet — Passerelle Internet sécurisée"]
    SW["Switch"]
    TECH["Serveurs techniques DHCP / DNS"]
    SMTP["Serveur SMTP"]
    WEB["Portail web"]
  end

  FW2["Pare-feu périphérie"]
  R2["Routeur"]
  NET["Internet"]

  PC --- R1
  APP --- R1
  MAIL --- R1
  R1 --> FW1 --> SW
  SW --- TECH
  SW --- SMTP
  SW --- WEB
  SW --> FW2 --> R2 --> NET
```

### Description textuelle officielle (Annexe 1)

#### 1. Topologie réseau

- **Segment interne sécurisé :** réseau interne réservé aux employés avec des contrôles d’accès stricts (firewalls).
- **DMZ (zone démilitarisée) :** héberge les applications web accessibles depuis l’extérieur et les API publiques.

#### 2. Applications et API

- **Application de gestion des dossiers judiciaires** (applicatif web interne, hébergé sur un serveur de la DMZ) : permet aux juges, avocats et administrateurs de gérer les dossiers des affaires.
- **API de communication interservices :** échange d’informations entre bases de données du ministère et partenaires externes.
- **Portail public des dossiers judiciaires :** site accessible au grand public pour consulter certaines informations (conforme à la législation en matière de confidentialité).

#### 3. Bases de données

- **Base de données sensibles :** dossiers judiciaires, données personnelles, preuves numériques.
- **Base de données publique :** informations non sensibles visibles par le public.

#### 4. Firewalls et dispositifs de sécurité réseau

- **Firewall en périphérie :** flux entrants/sortants entre Internet et la DMZ.
- **Firewall interne :** sépare les segments réseau internes des serveurs critiques.
- **IDS/IPS :** détection et prévention d’intrusions sur le réseau interne et la DMZ.

---

## Annexe 2 — Exemples de failles et cas d’usage

### 1. Injection SQL

- **Cas d’usage :** dans l’application de gestion des dossiers judiciaires, un champ de recherche n’est pas correctement sécurisé → requête SQL malveillante → extraction d’informations confidentielles.
- **Risques :** vol de données, accès non autorisé à la base sensible.

### 2. Cross-Site Scripting (XSS)

- **Cas d’usage :** le portail public ne valide pas correctement les entrées → injection de script → vol de cookies / redirection frauduleuse.
- **Risques :** prise de contrôle de session, redirection malveillante.

### 3. Cross-Site Request Forgery (CSRF)

- **Cas d’usage :** l’API interne employés n’empêche pas les requêtes non désirées → un attaquant force un utilisateur légitime à exécuter une action.
- **Risques :** modifications non autorisées, transactions sensibles.

### 4. Fuite de données via une API non sécurisée

- **Cas d’usage :** l’API interservices expose des infos sensibles via une mauvaise configuration d’authentification → accès sans authentification appropriée.
- **Risques :** exposition de données sensibles, violation de confidentialité.

---

## Mapping rapide sujet → compétences BC01 (aide)

| Partie du sujet | Compétences à couvrir |
|---|---|
| 1. Identification des menaces | **C1** plan d’audit · **C2** EBIOS / menaces |
| 2. Analyse des failles | **C2** causes · **C3** écarts / rapport |
| 3. Actions correctrices | **C4** plan d’action Tech/Org × Corr/Prév + interactions SI |
| 4. Compte rendu & conclusion | **C3** synthèse · **C5** feuille de route CSPN / cible de sécurité |
| Schéma + annexes failles | Socle, scénarios, preuves, priorisation |
