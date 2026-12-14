# Note d'apprentissage & révision orale — BC01

> Document de travail pour **MASIA Antoine**  
> Support PPTX : `output/MASIA-Antoine-soutenance-bloc-1.pptx`  
> Sujet : Ministère de la Justice — préparation CSPN ANSSI  
> Usage : lire **avant** l'oral pour comprendre ; survoler le jour J pour se remémorer

Ce document n'est pas un prompteur. Chaque slide est une leçon : on explique les concepts, on les relie au sujet, puis on indique ce qu'il faut dire en 10 minutes.

---

## Comment utiliser ce document

1. **Première lecture** : lire les sections « Comprendre » sans regarder le PPTX.
2. **Deuxième lecture** : ouvrir le PPTX à côté et vérifier que tu sais expliquer chaque bullet.
3. **Jour J** : relire uniquement les encadrés « À dire en 30–45 s ».

---

# PARTIE A — Les fondamentaux (à maîtriser avant les slides)

## A1. CSPN vs ISO 27001 — la confusion que le jury attend

| | **CSPN** | **ISO 27001** |
|---|---|---|
| Qui délivre ? | ANSSI (via un CESTI) | Organisme de certification accrédité |
| Quoi certifie-t-on ? | Un **produit** ou un **système ciblé** (la TOE) | L'**organisation** et son SMSI |
| Question posée | « Ce produit résiste-t-il à un attaquant modéré ? » | « L'orga gère-t-elle ses risques SI de façon systématique ? » |
| Durée d'évaluation | ~25 jours-homme | Audit documentaire + terrain (plusieurs semaines) |
| Dans le sujet | Objectif du Ministère | Complément long terme (SMSI) |

**Phrase type jury** : « CSPN certifie le SI judiciaire (le produit). ISO 27001 certifierait le Ministère en tant qu'organisation. »

### TOE — Target of Evaluation

La TOE est le **périmètre exact** soumis à la CSPN.  
Ici on propose : portail public + application dossiers judiciaires + API interservices + BDD sensible.

Tout ce qui est hors TOE (postes clients, réseau physique des tribunaux) n'est **pas** évalué. Mal définir la TOE = échec ou certificat inutile.

### CESTI

Laboratoire privé **agréé ANSSI** qui réalise l'évaluation technique. Exemples : Quarkslab, AMOSSYS, Thales.  
Il produit un rapport ; l'ANSSI décide ensuite d'attribuer (ou non) le certificat CSPN.

### PASSI

Label ANSSI pour les **prestataires d'audit**. Un « audit à blanc PASSI » avant le CESTI sert à vérifier que la cible de sécurité tient la route — moins cher qu'échouer devant le CESTI.

---

## A2. EBIOS Risk Manager — méthode ANSSI d'analyse de risques

EBIOS RM = 5 ateliers. Tu n'as pas le temps de tout dérouler à l'oral, mais tu dois savoir **où tu te situes** :

| Atelier | Nom | Ce que tu produis | Slide correspondante |
|---|---|---|---|
| 1 | Cadrage & socle | Périmètre, valeurs métier, biens supports, score socle 0–3 | Slides 2–4 |
| 2 | Sources de risque | Qui attaque ? (cybercriminel, insider…) | Slide 5 |
| 3 | Scénarios stratégiques | Impact métier si la VM est atteinte | Slide 5 |
| 4 | Scénarios opérationnels | Chemin d'attaque EE.1→EE.4 | Slide 5 |
| 5 | Traitement | Plan d'action, risques résiduels | Slides 8–9 |

### Valeur métier (VM) ≠ Bien support (BS)

- **VM** = ce que l'organisation veut vraiment protéger (ex. : dossiers judiciaires).
- **BS** = l'objet technique qui porte la VM (ex. : serveur BDD).

Erreur classique : dire « on protège le serveur ». Non : on protège **les dossiers** ; le serveur n'est qu'un support.

### DICT

Critères de sécurité français :

- **D**isponibilité — le service marche quand on en a besoin  
- **I**ntégrité — les données n'ont pas été altérées  
- **C**onfidentialité — seules les personnes autorisées y accèdent  
- **T**raçabilité — on peut prouver qui a fait quoi  

Pour les dossiers judiciaires : **C + I + T** dominent. Pour le portail public : **D + I**.

### Socle ANSSI (0–3)

Mesures de base notées de 0 (absent) à 3 (implémenté et contrôlé).  
Un score faible (ex. auth API à 1/3) **justifie** l'existence d'un scénario d'attaque dans les ateliers suivants.

### SR et EE

- **SR (Source de Risque)** = l'attaquant (cybercriminel, insider…).
- **EE (Événement Élémentaire)** = une étape du chemin d'attaque :  
  **Connaître → Rentrer → Trouver → Exploiter**.

---

## A3. Les 4 failles du sujet (Annexe 2) — CVSS 3.1

> Tous les scores sont en **CVSS 3.1** (pas v2, pas v4), calculés avec le calculateur officiel NVD :
> https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator

### Échelle de criticité CVSS 3.1 (NVD)

| Score | Niveau | Couleur (slides) |
|-------|--------|------------------|
| 9.0 – 10.0 | **Critique** | Rouge |
| 7.0 – 8.9 | **Élevée** | Orange |
| 4.0 – 6.9 | **Moyenne** | Ambre |
| 0.1 – 3.9 | **Faible** | Vert |

### Synthèse des 4 vecteurs (sujet Justice)

| ID | Faille | Score 3.1 | Niveau | Vecteur de base |
|----|--------|-----------|--------|-----------------|
| VULN-01 | SQLi app dossiers | **8.8** | Élevée | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` |
| VULN-02 | API sans auth | **9.1** | Critique | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N` |
| VULN-03 | XSS stocké | **8.2** | Élevée | `AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:L/A:N` |
| VULN-04 | CSRF API | **6.5** | Moyenne | `AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N` |

Liens directs calculateur (à rouvrir pour justifier devant le jury) :

- SQLi 8.8 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H&version=3.1
- API 9.1 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N&version=3.1
- XSS 8.2 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:L/A:N&version=3.1
- CSRF 6.5 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N&version=3.1

### Comment lire un vecteur CVSS 3.1

| Abréviation | Signification | Exemple SQLi |
|-------------|---------------|--------------|
| **AV** Attack Vector | D'où vient l'attaque | N = Network (Internet) |
| **AC** Attack Complexity | Difficulté | L = Low (facile) |
| **PR** Privileges Required | Droits nécessaires | N = None (sans compte) |
| **UI** User Interaction | Victime doit cliquer ? | N = None / R = Required |
| **S** Scope | Change-t-on de composant ? | U = Unchanged / C = Changed |
| **C / I / A** | Impact Confidentialité / Intégrité / Disponibilité | H / L / N |

### VULN-01 — SQLi (OWASP A05:2025 / CWE-89) — 8.8 Élevée

**Pourquoi 8.8** : accès réseau, complexité basse, aucune interaction utilisateur, impacts C/I/A tous High (lecture + modification + éventuelle destruction de tables). Mais **PR:L** : l'app dossiers est réservée aux utilisateurs authentifiés (juges, avocats, admins), il faut donc un compte de bas niveau. Sans authentification (PR:N), on monterait à 9.8 Critique.

**Pourquoi quand même P1** : le score CVSS mesure la faille technique, pas l'enjeu métier. Elle touche VM1 (dossiers judiciaires, gravité 4) et un simple compte avocat suffit : la priorité vient de CVSS × gravité de la VM.

**Où (Annexe 2)** : champ de recherche de l'**application de gestion des dossiers judiciaires** (hébergée en DMZ) — pas le portail public.

**Mécanisme** : concaténation SQL ; payload `' OR 1=1--` → table entière.

**Remède** : requêtes préparées + compte BDD moindre privilège.

### VULN-02 — API sans auth (OWASP A07:2025 / CWE-287) — 9.1 Critique

**Pourquoi 9.1** : même exploitabilité que la SQLi, mais **A:N** (pas d'impact disponibilité direct) → score un cran en dessous du maximum. Et **PR:N** : aucun compte requis, d'où un score supérieur à la SQLi.

**Mécanisme** : `GET /api/dossiers` sans token → HTTP 200 + données.

**Remède** : JWT / OAuth2 + API Gateway.

### VULN-03 — XSS stocké (OWASP A05:2025 / CWE-79) — 8.2 Élevée

**Où (Annexe 2)** : **portail public** des dossiers judiciaires.

**Pourquoi 8.2** : UI:R (la victime doit ouvrir la page), Scope Changed (navigateur victime), **C:H** justifié ici car vol de session juge/avocat sur portail Justice (confidentialité haute), I:L, A:N.

**Remède** : échappement sorties + CSP + cookies HttpOnly.

### VULN-04 — CSRF (OWASP A01:2025 / CWE-352) — 6.5 Moyenne

**Pourquoi 6.5** : UI:R obligatoire, pas d'impact confidentialité direct (C:N), mais **I:H** (modification de dossier judiciaire).

**Remède** : jeton anti-CSRF + SameSite=Strict.

### Phrase type à l'oral

> « Tous les scores sont en CVSS 3.1, calculés sur le calculateur NVD. Une critique — l'API sans authentification à 9.1. La SQLi est à 8.8 élevée, car il faut un compte, mais elle reste P1 : elle touche les dossiers judiciaires. XSS à 8.2 élevée, CSRF à 6.5 moyenne. »

## A4. Schéma réseau (Annexe 1) — ce qu'il faut en tirer

Trois zones :

1. **Internet** → attaquants potentiels  
2. **DMZ** : portail web, app dossiers judiciaires (texte Annexe 1), SMTP, DHCP/DNS — exposés, donc cibles prioritaires  
3. **Réseau interne** : postes, serveurs appli, messagerie, **BDD sensible**

Deux **pare-feu** séparent les zones + **IDS/IPS**.

**Points positifs à citer** (crédibilité) : double firewall, séparation BDD publique/sensible, présence IDS/IPS.  
**Faiblesses** : si l'app dossiers (DMZ) est vulnérable à la SQLi, un pivot vers la BDD sensible reste possible si les droits applicatifs sont trop larges.

Sur le PPTX : **slide 3** (schéma officiel).

---

## A5. Cadre légal (slide 2) — avec sources

- **Art. 323-1 Code pénal (STAD)** : tester un SI sans autorisation écrite = infraction. D'où la **convention d'audit signée**.  
  Source : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052655
- **RGPD (UE) 2016/679** : données judiciaires = données personnelles. Une fuite = notification sous **72 h** (art. 33).  
  Source : https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=fr  
  CNIL pratique : https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles
- **NIS2 (UE) 2022/2555** : le Ministère = entité essentielle → obligations cybersécurité / notification.  
  Source : https://eur-lex.europa.eu/eli/dir/2022/2555/oj?locale=fr
- **Ministère de la Justice** (commanditaire) : https://www.justice.gouv.fr/

Voir aussi **Partie E** (liste complète des URLs) et **slide 11** du PPTX.

---

## A6. Outils — savoir justifier le choix

| Outil | Couche | Pourquoi ici |
|---|---|---|
| Burp Suite / OWASP ZAP | Web / API | Tester SQLi, XSS, CSRF, API sans auth |
| Nessus | Infra / réseau | CVE, configs, patchs manquants sur firewalls / serveurs |
| Semgrep | Code (SAST) | Détecter concat SQL, entrées non validées avant la prod |
| Trivy | Conteneurs (SCA) | CVE dans images / dépendances |
| SIEM | Logs | Corréler les événements ; sans SIEM, EE.3 « Trouver » est silencieux |

**Boîte grise** : comptes fonctionnels + docs, pas de DoS sur prod. Justifié parce que les données judiciaires sont trop sensibles pour un test « boîte noire » agressif en production.

---

## A7. Plan d'action C4 — les 4 cases obligatoires

Le jury BC01 attend explicitement :

1. **Technique correctif** — corriger la faille maintenant  
2. **Technique préventif** — empêcher qu'elle revienne (SAST, WAF…)  
3. **Organisationnel correctif** — process immédiat (revues de droits, notification CNIL…)  
4. **Organisationnel préventif** — politique, formation, veille  

+ **Interactions SI** : BDD, API, réseau, logs — pas seulement « patcher l'appli ».

---

# PARTIE B — Slide par slide (11 slides)

| # | Slide | Partie du sujet | Temps |
|---|-------|-----------------|-------|
| 1 | Titre | Contexte | 0:30 |
| 2 | Plan d'audit & cadre légal (C1) | Partie 1 | 1:00 |
| 3 | Schéma réseau (Annexe 1) | Partie 1 / 2 | 0:45 |
| 4 | EBIOS : valeurs métier & socle (C2) | Partie 1 | 0:45 |
| 5 | Menaces & scénarios (C2) | Partie 1 | 1:00 |
| 6 | Synthèse d'audit & écarts (C3) | Partie 2 | 0:45 |
| 7 | Zoom vulnérabilités & analyse (C3) | Partie 2 | 1:15 |
| 8 | Plan d'action (C4) | Partie 3 | 1:15 |
| 9 | Feuille de route CSPN (C5) | Partie 4 | 0:45 |
| 10 | Conclusion & décisions | Partie 4 | 0:45 |
| 11 | Sources | — | 0:15 |

Total ≈ 9 min — garde 1 min de marge.

---

## Slide 1 — Titre : Audit de sécurité & préparation CSPN

### Comprendre

Tu te présentes en **consultant** mandaté pour préparer la CSPN du SI Justice.  
Tu poses tout de suite la nuance CSPN / ISO 27001 (voir A1) : ça montre que tu maîtrises le cadre ANSSI, pas seulement le buzzword.

Fil conducteur C1→C5 : plan d'audit (C1) → EBIOS / risques (C2) → synthèse & vulnérabilités (C3) → plan d'action (C4) → feuille de route CSPN (C5).

### À dire (~30 s)

> « Bonjour, MASIA Antoine. Je suis mandaté pour préparer la CSPN ANSSI sur le SI du Ministère de la Justice. Attention : la CSPN certifie le produit — la TOE — pas l'organisation : ça, c'est ISO 27001. Je vais dérouler plan d'audit, EBIOS, failles, plan d'action, puis feuille de route CSPN. »

---

## Slide 2 — Plan d'audit & cadre légal (C1)

### Comprendre

Sans **périmètre signé**, pas d'audit légal (art. 323-1).  
Périmètre **IN** = ce que le sujet donne : apps web (portail public + app dossiers), API, BDD, réseau.  
Périmètre **OUT** = ce que tu exclus volontairement pour rester réaliste (postes clients, partenaires externes).

Approche **boîte grise** : tu as des comptes et de la doc, tu ne stresses pas la prod. Sur le portail public, une passe boîte noire complémentaire est pertinente.

Le **tableau** de la slide répond directement à la Partie 1 du sujet : pour chaque faille probable, l'outil et la technique.

| Faille | Outil | Technique |
|---|---|---|
| SQLi (app dossiers) | Burp / ZAP | Fuzzing du champ de recherche |
| XSS (portail) | Burp / ZAP | Injection de script |
| CSRF (API employés) | Burp Repeater | Requête forgée sans jeton |
| API sans auth | Burp / Postman | Appel sans JWT, énumération |
| Réseau | Nessus + revue FW | Scan CVE, test de segmentation |

**Tests supplémentaires** (question « éventuellement » du sujet) : contre-audit après correctifs, audit à blanc PASSI, re-test de la segmentation DMZ → interne.

### À dire (~60 s)

> « Commanditaire : RSSI / DSI Justice. Périmètre : apps web, API, BDD et réseau ; exclus : postes clients et partenaires. Boîte grise + revue de code, boîte noire sur le portail. Pour chaque faille probable, j'ai un outil : Burp/ZAP pour SQLi, XSS, CSRF et API, Nessus et revue des règles pare-feu pour le réseau. Cadre légal : convention signée (art. 323-1), RGPD, NIS2. »

**Si question** « Pourquoi pas boîte noire partout ? » → données judiciaires + risque DoS + besoin de preuves reproductibles.

---

## Slide 3 — Schéma réseau (Annexe 1)

### Comprendre

L'image est le schéma officiel du sujet. À lire de gauche à droite :

- **Réseau interne** : postes client, serveurs d'applications, messagerie, routeur.
- **DMZ** (« passerelle Internet sécurisée ») : switch, DHCP/DNS, SMTP, portail web. Le texte de l'Annexe 1 y place aussi l'**app dossiers judiciaires**.
- **Internet** : routeur, extérieur non maîtrisé.

Deux pare-feu (périphérie + interne) et un IDS/IPS.

**Analyse réseau** (Partie 2 du sujet) : scan Nessus DMZ + interne, revue des règles des 2 pare-feu (flux autorisés DMZ → interne), vérification que l'IDS/IPS remonte bien des alertes.

### À dire (~45 s)

> « Voici le schéma du sujet : trois zones, deux pare-feu, un IDS/IPS. C'est un bon point de départ. La surface d'attaque, ce sont les services web en DMZ : l'app dossiers et le portail public. Le risque principal : un service DMZ compromis sert de pivot vers la BDD sensible. »

---

## Slide 4 — EBIOS : valeurs métier & socle (C2)

### Comprendre

Trois VM issues du sujet :

| VM | Contenu | Bien support | Gravité | DICT dominant |
|---|---|---|---|---|
| VM1 | Dossiers judiciaires | BDD sensible | 4 | C / I / T |
| VM2 | Portail public des affaires | Portail web DMZ | 3 | D / I |
| VM3 | Échanges interservices | API | 4 | C / I |

Socle faible sur **auth API** et **logs** → ça ouvre les scénarios de la slide 5.  
Séparation DMZ/interne un peu meilleure (2/3) → à citer comme point positif.

### À dire (~45 s)

> « Je distingue valeurs métier et biens supports. Priorité : dossiers judiciaires, gravité 4 — RGPD, risque pénal, confiance publique. Le socle ANSSI est faible sur l'authentification API et les logs : c'est ce qui rend les scénarios suivants crédibles. »

---

## Slide 5 — Menaces & scénarios (C2)

### Comprendre

Deux sources de risque réalistes :

- **SR1 cybercriminel** : motivation/ressources élevées → exfiltration dossiers.  
- **SR2 insider** (avocat / admin) : abus de droits, défaut RBAC.

Scénario prioritaire :

1. **EE.1 Connaître** — SQLi sur le champ de recherche de l'**app dossiers** (Annexe 2)  
2. **EE.2 Rentrer** — pivot via compte applicatif trop privilégié (*hypothèse d'audit*)  
3. **EE.3 Trouver** — extraction credentials / dossiers sans alerte, logs non centralisés (*hypothèse d'audit*)  
4. **EE.4 Exploiter** — exfiltration, ou directement via l'**API sans auth** (Annexe 2)

Sois honnête à l'oral : EE.2 et EE.3 ne sont pas écrits dans le sujet, ce sont des **hypothèses** que l'audit doit confirmer.

### À dire (~60 s)

> « Scénario prioritaire : SQLi sur l'app dossiers hébergée en DMZ, puis pivot vers la BDD sensible via un compte applicatif sur-privilégié, puis exfiltration. Le premier et le dernier maillon viennent de l'Annexe 2 ; les deux du milieu sont des hypothèses que l'audit vérifiera. Cause racine : pas de requêtes préparées, compte BDD trop fort, pas de SIEM. »

---

## Slide 6 — Synthèse d'audit & écarts (C3)

### Comprendre

Message direction : **risque global critique → CSPN impossible en l'état**.

Toujours commencer par **1–2 points positifs** (double firewall, IDS/IPS, séparation BDD) : un auditeur crédible n'est pas alarmiste gratuit.

Tableau d'écarts : OWASP Top 10 + non-conformité hygiène ANSSI. Couleurs = criticité CVSS 3.1 (rouge critique, orange élevée, ambre moyenne).

### À dire (~45 s)

> « Points positifs : double firewall, IDS/IPS, BDD séparées. Scores en CVSS 3.1 (NVD) : API sans auth 9.1 critique, SQLi 8.8 et XSS 8.2 élevées, CSRF 6.5 moyenne. La SQLi et l'API sont les P1. En l'état, zéro chance de CSPN. »

---

## Slide 7 — Zoom vulnérabilités & analyse (C3)

### Comprendre

Structure pour chaque faille (attendu C3) : **Constat → Preuve → Cause racine → Risque métier → Recommandation**.

La colonne **Outil d'analyse** répond à la Partie 2 du sujet. Les deux lignes au-dessus du tableau répondent aux deux autres questions de la Partie 2 : **analyse réseau** (Nessus, revue FW1/FW2, corrélation IDS/IPS) et **mise en place** (convention, comptes d'audit, scans planifiés, contre-audit).

| Faille | Où (Annexe 2) | Outil |
|---|---|---|
| SQLi | App dossiers | Burp / ZAP + Semgrep |
| API sans auth | API interservices | Burp / Postman |
| XSS | Portail public | Burp / ZAP |
| CSRF | API interne employés | Burp Repeater |

**Mise en place** : convention signée, comptes d'audit dédiés, scans planifiés en fenêtre de maintenance.

Cause racine **organisationnelle** : pas de SAST en CI, pas de revue de code, pas de politique d'auth API.

### À dire (~75 s)

> « VULN-01 : SQLi sur l'app dossiers, CVSS 3.1 = 8.8, car un compte est requis — concaténation SQL et compte SUPERUSER ; P1 car VM1. VULN-02 : API interservices sans token, 9.1. Ce sont les P1. XSS sur le portail public 8.2, CSRF sur l'API employés 6.5. Derrière, une cause organisationnelle : pas de SAST ni de revue de code. »

---

## Slide 8 — Plan d'action (C4)

### Comprendre

La colonne **Case C4** rend les 4 cases visibles :

| Case | Actions |
|---|---|
| Tech. correctif | Requêtes préparées (SQLi), JWT + gateway (API), moindre privilège BDD + MFA admins, TLS/mTLS, échappement + CSP (XSS), jeton anti-CSRF + SameSite (CSRF), mises à jour / patchs, revue FW + segmentation |
| Tech. préventif | SAST/SCA en CI, WAF, SIEM branché sur l'IDS/IPS |
| Org. correctif | Revue des droits, procédure notification CNIL 72 h |
| Org. préventif | PSSI applicative, formation OWASP |

**Une correction par faille** : le sujet demande un plan « pour chaque faille » → les 4 failles de l'Annexe 2 ont chacune leur ligne corrective.

**Exemples cités par le sujet** : mises à jour (patchs, 0 CVE critique au scan Nessus), segmentation réseau, politiques d'accès renforcées (moindre privilège, MFA, revue des droits), monitoring (SIEM). Tous sont dans le tableau.

**Communications réseau / API** (Partie 3 du sujet) : TLS 1.3 partout, mTLS avec les partenaires, API Gateway, revue des flux pare-feu DMZ → interne.

**Monitoring continu** : brancher l'IDS/IPS existant sur un SIEM avec alertes.

KPI : 0 SQLi au contre-audit, 401 sans token, 0 SUPERUSER, 0 flux HTTP clair, build bloqué si CVSS > 7.

### À dire (~75 s)

> « Quatre cases. Technique correctif, sous 15 jours : requêtes préparées, JWT et gateway, moindre privilège BDD avec MFA admin, TLS et mTLS avec les partenaires ; sous 30 jours : échappement et CSP contre le XSS, jeton anti-CSRF, patchs et segmentation. Technique préventif : SAST/SCA en CI, WAF, SIEM. Organisationnel correctif : revue des droits et procédure CNIL 72 h. Organisationnel préventif : PSSI et formation OWASP. Chaque ligne a un responsable et un KPI. »

---

## Slide 9 — Feuille de route CSPN (C5)

### Comprendre

La **cible de sécurité** (document CSPN) reprend ce qu'EBIOS a produit : biens sensibles, menaces, hypothèses (admin de confiance, réseau physique hors périmètre), fonctions de sécurité (MFA, RBAC, TLS, journalisation).

| Phase | Quand | Contenu |
|---|---|---|
| Remédiation P1–P2 | M1–M2 | Corriger avant tout dépôt |
| Doc cible de sécurité | M3 | Formaliser TOE + menaces |
| Audit à blanc PASSI | M4 | Filet de sécurité |
| CESTI | M5–M6 | Évaluation ~25 j/h → certificat |

**Ne jamais** envoyer au CESTI un SI encore vulnérable à la SQLi.

Distinctions si question : **Certification** (CSPN) ≠ **Qualification** (PASSI) ≠ **Accréditation** (COFRAC).

### À dire (~45 s)

> « TOE proposée : SI judiciaire. CSPN = produit ; ISO 27001 = SMSI. Planning : corriger P1 en M1–M2, documenter en M3, audit à blanc PASSI en M4, CESTI en M5–M6. EBIOS alimente directement la cible de sécurité. »

---

## Slide 10 — Conclusion & décisions

### Comprendre

Tu n'es pas là pour réciter un cours : tu demandes une **décision** (budget / planning P1 + audit à blanc).

- **Court terme** : SQLi + auth API + droits BDD → version candidate CSPN  
- **Moyen terme** : PSSI, référentiel dev, SAST/SCA, formation  
- **Long terme** : CSPN sur le SI + ISO 27001 sur le Ministère  

Standards : OWASP ASVS, OWASP Top 10, guide Hygiène ANSSI, ISO 27002.

### À dire (~45 s)

> « Je demande la validation du plan P1 sous 15 jours et le budget audit à blanc PASSI. En l'état, le SI ne peut pas passer la CSPN. Avec ce plan, c'est réaliste sous six mois. »

---

## Slide 11 — Sources

### Comprendre

Slide de référence, liens cliquables. Tu ne la lis pas : tu la montres et tu t'en sers si le jury demande une source (voir Partie E).

### À dire (~15 s)

> « Toutes mes références sont ici : Légifrance pour le 323-1, EUR-Lex pour RGPD et NIS2, le calculateur NVD pour les scores, OWASP pour les failles. »

---

# PARTIE C — Questions jury fréquentes (réponses courtes)

**Q. Différence CSPN / Critères Communs ?**  
CSPN = évaluation française allégée (~25 j/h), niveau attaquant modéré. CC = plus long, niveaux EAL, souvent plus cher.

**Q. Pourquoi EBIOS et pas ISO 27005 seul ?**  
EBIOS RM est la méthode de référence ANSSI en France ; elle produit directement les éléments de la cible de sécurité CSPN.

**Q. Comment prioriser les failles ?**  
CVSS × exposition (public vs interne) × criticité métier (gravité VM). SQLi de l'app dossiers (DMZ) sur VM1 = priorité absolue.

**Q. Que faire si le correctif SQLi casse l'appli ?**  
WAF en compensation temporaire (mesure palliative), correctif code en parallèle, tests de non-régression, jamais laisser le WAF comme seule défense durable.

**Q. Lien avec le bloc 2 ?**  
BC01 corrige et prépare la CSPN. BC02 pose la politique durable (PSSI, DevSecOps, formation) pour que les failles ne reviennent pas.

---

# PARTIE D — Lexique express (fiche recto-verso)

| Terme | En une phrase |
|---|---|
| **ANSSI** | Agence nationale française de cybersécurité |
| **CSPN** | Certification produit/SI par ANSSI via CESTI |
| **TOE** | Périmètre exact évalué |
| **CESTI** | Labo agréé qui teste la TOE |
| **PASSI** | Prestataire d'audit labellisé ANSSI |
| **SMSI** | Système de management de la sécurité (ISO 27001) |
| **EBIOS RM** | Méthode d'analyse de risques ANSSI (5 ateliers) |
| **VM / BS** | Valeur métier / bien support |
| **DICT** | Dispo, Intégrité, Confidentialité, Traçabilité |
| **CVSS 3.1** | Score de sévérité 0–10 (NVD, pas v2) |
| **SAST / SCA** | Analyse code / analyse dépendances |
| **WAF** | Pare-feu applicatif web devant le portail |
| **JWT** | Jeton d'auth pour API |
| **RBAC** | Droits par rôles |
| **DMZ** | Zone exposée entre Internet et réseau interne |
| **SIEM** | Centralisation / corrélation des logs |
| **ASVS** | Référentiel de vérif. sécu applicative OWASP |
| **NIS2** | Directive UE cybersécurité (entités essentielles) |
| **RGPD** | Protection des données personnelles |
| **STAD** | Infractions sur SI (art. 323-1 et s.) |

---


---

# PARTIE E — Sources officielles (URLs à connaître)

> À avoir sous la main si le jury demande « quelle est votre source ? ».  
> Sur le PPTX : slide **11 — Sources**.

## Cadre légal & institutionnel

| Référence | Ce que ça dit pour l'audit | URL officielle |
|-----------|----------------------------|----------------|
| **Art. 323-1 Code pénal (STAD)** | Accès ou maintien frauduleux dans un SI = délit. Sans convention d'audit signée, tester = infraction. Al. 3 : peines aggravées si STAD de données personnelles mis en œuvre par l'État (cas Ministère). | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052655 |
| **Chapitre STAD (323-1 à 323-8)** | Ensemble des atteintes aux systèmes de traitement automatisé de données. | https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006149839 |
| **RGPD — Règlement (UE) 2016/679** | Protection des données à caractère personnel. Violation -> notification (art. 33 : 72 h à l'autorité). | https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=fr |
| **RGPD — synthèse EUR-Lex** | Résumé officiel du règlement. | https://eur-lex.europa.eu/FR/legal-content/summary/general-data-protection-regulation-gdpr.html |
| **CNIL — notification de violation** | Procédure pratique notification 72 h. | https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles |
| **NIS2 — Directive (UE) 2022/2555** | Obligations cybersécurité / notification pour entités essentielles (dont administration). | https://eur-lex.europa.eu/eli/dir/2022/2555/oj?locale=fr |
| **Ministère de la Justice** | Site institutionnel du commanditaire du sujet. | https://www.justice.gouv.fr/ |
| **ANSSI — CSPN** | Cadre Certification de Sécurité de Premier Niveau. | https://cyber.gouv.fr/la-certification-cspn |
| **ANSSI — guide Hygiène** | Mesures de base (référence plan d'action / socle). | https://cyber.gouv.fr/publications/guide-dhygiene-informatique |

## Scoring & vulnérabilités

| Référence | Usage | URL officielle |
|-----------|-------|----------------|
| **Calculateur CVSS 3.1 (NVD)** | Calculer / justifier chaque score Base. | https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator |
| **Spécification CVSS 3.1 (FIRST)** | Comprendre les métriques AV/AC/PR/UI/S/C/I/A. | https://www.first.org/cvss/v3-1/specification-document |
| **OWASP Top 10:2025** | Cartographie A01, A05, A07… | https://owasp.org/Top10/2025/ |
| **A01:2025 Broken Access Control** (CSRF / contrôle d'accès) | https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/ | |
| **A05:2025 Injection** (SQLi, XSS) | https://owasp.org/Top10/2025/A05_2025-Injection/ | |
| **A07:2025 Authentication Failures** (API sans auth) | https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/ | |
| **OWASP ASVS** | Référentiel de vérification applicative (niveaux L1/L2/L3). | https://asvs.owasp.org/ |
| **OWASP Cheat Sheet — SQL Injection** | Remèdes requêtes préparées. | https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html |
| **OWASP Cheat Sheet — XSS** | Remèdes échappement / CSP. | https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html |
| **OWASP Cheat Sheet — CSRF** | Jeton synchronizer / SameSite. | https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html |
| **CWE-89 SQLi** | Classification MITRE. | https://cwe.mitre.org/data/definitions/89.html |
| **CWE-79 XSS** | https://cwe.mitre.org/data/definitions/79.html | |
| **CWE-352 CSRF** | https://cwe.mitre.org/data/definitions/352.html | |
| **CWE-287 Improper Authentication** | https://cwe.mitre.org/data/definitions/287.html | |

## Liens CVSS 3.1 préremplis (nos 4 failles)

- SQLi 8.8 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H&version=3.1
- API 9.1 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N&version=3.1
- XSS 8.2 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:L/A:N&version=3.1
- CSRF 6.5 : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?vector=AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N&version=3.1


*Fin du document — relire Partie A une fois, Partie B avant l'oral, Partie D le matin J, Partie E pour les sources.*
