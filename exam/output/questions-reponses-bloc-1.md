# Questions / réponses — BC01 (slide par slide)

> Candidat : **MASIA Antoine** · Support : `output/MASIA-Antoine-soutenance-bloc-1.pptx`  
> Cette note répond à mes questions sur les termes des slides. Pour chaque terme : **ce que c'est**, **pourquoi il est sur la slide**, et une **phrase à dire** si le jury pose la question.

---

## Slide 2 — Plan d'audit & cadre légal

### C'est quoi un contre-audit ?

C'est **refaire les mêmes tests après les corrections** pour vérifier qu'elles fonctionnent vraiment.

Exemple : la SQLi a été corrigée avec des requêtes préparées. Au contre-audit, je rejoue exactement les mêmes payloads avec Burp/ZAP. Si plus rien ne passe, la faille est fermée ; sinon, le correctif est incomplet.

> « Un correctif non vérifié n'est pas un correctif : le contre-audit prouve que la faille est fermée. »

### C'est quoi un audit à blanc PASSI ?

- **PASSI** = *Prestataire d'Audit de la Sécurité des Systèmes d'Information*. C'est un **label délivré par l'ANSSI** à des sociétés d'audit dont la compétence et la méthode ont été vérifiées.
- **Audit « à blanc »** = une **répétition générale** : on fait auditer le SI par un prestataire PASSI **comme si c'était l'évaluation officielle**, mais sans enjeu.

**Pourquoi** : l'évaluation CSPN par le CESTI coûte cher et prend du temps. Si le SI échoue, il faut tout recommencer. L'audit à blanc permet de trouver les derniers problèmes **avant** de payer l'évaluation officielle.

> « L'audit à blanc PASSI, c'est l'examen blanc avant le vrai examen CSPN. »

### Pourquoi l'article 323-1 du Code pénal ?

L'art. 323-1 punit le fait **d'accéder ou de se maintenir frauduleusement** dans un **STAD** (*Système de Traitement Automatisé de Données*, c'est-à-dire un système informatique).

| Cas | Peine maximale |
|---|---|
| Accès ou maintien frauduleux | 3 ans de prison et 100 000 € d'amende |
| Avec suppression / modification de données ou panne | 5 ans et 150 000 € |
| Si le STAD contient des **données personnelles mises en œuvre par l'État** | **7 ans et 300 000 €** |

**Pourquoi c'est sur ma slide** : un test d'intrusion, techniquement, **c'est une intrusion**. Sans autorisation écrite, l'auditeur commet une infraction. Et ici, c'est le cas aggravé (SI de l'État avec données personnelles).

La solution : une **convention d'audit signée** par le commanditaire (périmètre, dates, techniques autorisées, contacts d'urgence). C'est elle qui rend l'intrusion « autorisée » et donc légale.

> « Sans convention signée, mon pentest est une infraction au 323-1 — ici en version aggravée, car c'est un SI de l'État. »

### Pourquoi le RGPD ?

**RGPD** = *Règlement Général sur la Protection des Données* (règlement UE 2016/679), applicable depuis mai 2018.

Les dossiers judiciaires contiennent des **données personnelles** (noms, adresses, situations familiales) et même des **données sur les infractions et condamnations**, que le RGPD protège spécialement (art. 10).

Ce que le RGPD impose ici :

- **Art. 32** : sécuriser les données (chiffrement, contrôle d'accès…) → c'est tout mon plan d'action.
- **Art. 33** : notifier la **CNIL sous 72 h** en cas de violation de données → d'où la ligne « procédure CNIL 72 h » slide 8.
- **Art. 37** : une autorité publique doit avoir un **DPO**.

**Bonus jury** : les traitements de la justice *pénale* (enquêtes, poursuites) relèvent plus précisément de la **directive « Police-Justice » 2016/680**, transposée dans la loi Informatique et Libertés. Les principes de sécurité sont les mêmes.

> « Les dossiers contiennent des données personnelles et pénales : le RGPD impose de les sécuriser et de notifier la CNIL sous 72 h en cas de fuite. »

### Pourquoi NIS2 ?

**NIS2** = directive UE 2022/2555 sur la **cybersécurité des entités essentielles et importantes**. Elle remplace NIS1 (2016).

Les **administrations publiques centrales** (donc un ministère) sont dans son champ. Elle impose :

- des **mesures de gestion des risques** (analyse de risques, gestion des vulnérabilités, chiffrement, MFA, sécurité de la chaîne d'approvisionnement…) ;
- la **déclaration des incidents** : alerte précoce sous **24 h**, notification sous **72 h**, rapport final sous **1 mois**.

En France, elle est transposée par la loi dite « résilience » : vérifie son statut exact avant l'oral si le jury creuse.

> « NIS2 fait du Ministère une entité essentielle : la gestion des risques et la déclaration d'incidents deviennent des obligations légales. »

### Que veut dire SQLi (et surtout le « i ») ?

**SQLi = SQL injection**, en français **injection SQL**. Le « i » = **injection**.

- **SQL** (*Structured Query Language*) = le langage utilisé pour parler à une base de données.
- **Injection** = l'attaquant **injecte** du code SQL dans un champ prévu pour du texte (ici, le champ de recherche de l'app dossiers).

Exemple : l'application construit la requête en collant le texte saisi :

`SELECT * FROM dossiers WHERE nom = '` + saisie + `'`

Si je saisis `' OR 1=1--` :

- `'` ferme la chaîne de texte ;
- `OR 1=1` ajoute une condition **toujours vraie** ;
- `--` transforme le reste de la requête en commentaire.

Résultat : la base renvoie **tous** les dossiers.

Même logique pour **XSS** (*Cross-Site Scripting* : injection de JavaScript dans une page) et **CSRF** (*Cross-Site Request Forgery* : falsification de requête).

### Burp Suite, c'est quoi par rapport à ZAP ?

Les deux sont des **proxys d'interception** : ils se placent entre ton navigateur et le serveur, ce qui te permet de **voir, modifier et rejouer** chaque requête HTTP.

| | **Burp Suite** | **OWASP ZAP** |
|---|---|---|
| Éditeur | PortSwigger (société anglaise) | Projet open source (anciennement OWASP) |
| Prix | Community gratuite (limitée) · Pro payante | Gratuit |
| Usage | **Référence des pentesteurs professionnels** | Très bon, souvent utilisé en automatique (CI) |
| Modules clés | Proxy, **Repeater** (rejouer une requête), **Intruder** (fuzzing), Scanner (Pro) | Proxy, scan actif/passif, fuzzer |

Si tu connais ZAP, tu connais le principe de Burp : même logique, interface différente.

> « J'utilise Burp en manuel pour exploiter et prouver, ZAP en automatique pour balayer. »

### Que veulent dire « fuzzing » et « payload » ?

- **Payload** = la **charge utile** : la donnée piégée que j'envoie pour déclencher la faille. Ex. `' OR 1=1--` pour une SQLi, `<script>alert(1)</script>` pour un XSS.
- **Fuzzing** = envoyer **automatiquement des centaines de payloads différents** (caractères spéciaux, textes très longs, valeurs inattendues) dans un champ, puis observer les réponses du serveur : erreur SQL, temps de réponse anormal, contenu différent.

> « Le fuzzing, c'est bombarder un champ de payloads pour voir lequel fait réagir le serveur. »

### Que veut dire « enum endpoints » (surtout « enum ») ?

- **Enum = énumération** : **lister méthodiquement** tout ce qui existe.
- **Endpoint** = une **adresse d'API** qui fait une action, ex. `GET /api/v1/dossiers/42`.

**Énumérer les endpoints** = découvrir toutes les routes de l'API, y compris celles qui ne sont pas documentées :

- lire la documentation si elle est exposée (Swagger / OpenAPI) ;
- tester une liste de noms courants (`/admin`, `/users`, `/export`…) avec des outils comme ffuf ;
- **changer les identifiants** : `/dossiers/42` → `/dossiers/43`, `/44`…

But : trouver un endpoint qui répond **sans authentification** (la faille de l'Annexe 2) ou qui donne accès aux données d'un autre utilisateur.

### Que veulent dire « Réseau / FW / IDS », « Nessus + revue règles FW » et « Scan CVE, tests segmentation DMZ » ?

- **FW** = *firewall* = **pare-feu** : filtre les flux réseau selon des règles (qui peut parler à qui, sur quel port).
- **IDS** = *Intrusion Detection System* : **détecte** les attaques et lève des alertes (voir slide 3).
- **Nessus** = **scanner de vulnérabilités** (éditeur Tenable). Il interroge chaque machine, identifie les logiciels et leurs versions, et les compare à une base de failles connues.
- **CVE** = *Common Vulnerabilities and Exposures* : l'**identifiant unique** d'une faille publique connue, ex. `CVE-2021-44228` (Log4Shell). **Scan CVE** = chercher les logiciels non patchés qui ont une CVE connue.
- **Revue des règles FW** = **lire les règles** des deux pare-feu pour trouver celles trop permissives, ex. « tout autoriser de la DMZ vers le réseau interne ».
- **Test de segmentation DMZ** = depuis une machine de la DMZ, **essayer de joindre** la BDD sensible et le réseau interne. Si ça passe alors que ça ne devrait pas, le cloisonnement est cassé.

> « Nessus me dit ce qui n'est pas à jour, la revue FW me dit ce qui est trop ouvert, le test de segmentation me prouve si un pivot est possible. »

---

## Slide 3 — Schéma réseau

### C'est quoi IDS / IPS ?

| | **IDS** — *Intrusion Detection System* | **IPS** — *Intrusion Prevention System* |
|---|---|---|
| Rôle | **Détecte** et alerte | **Détecte et bloque** |
| Comparaison | Une **alarme** | Un **vigile** qui ferme la porte |
| Risque | Alerte ignorée si personne ne regarde | Faux positif = bloque un flux légitime |

Il analyse le trafic et compare à des signatures d'attaques connues (ex. motif de SQLi) ou à des comportements anormaux. Exemples : Suricata, Snort.

**Limite** : sans **SIEM** ni équipe qui lit les alertes, un IDS ne sert presque à rien → d'où la ligne SIEM du plan d'action.

### C'est quoi la DMZ et un « service DMZ » ?

- **DMZ** = *DeMilitarized Zone* (zone démilitarisée) : un **réseau tampon** entre Internet et le réseau interne, isolé par deux pare-feu.
- **Service DMZ** = un serveur placé dans cette zone parce qu'il doit être **joignable depuis l'extérieur** : portail web, app dossiers, SMTP (mail), DNS.

Principe : si un service DMZ est piraté, l'attaquant est **coincé dans la DMZ** et ne doit pas pouvoir atteindre le réseau interne. Mon risque principal, c'est justement qu'il puisse **pivoter** de la DMZ vers la BDD sensible.

---

## Slide 4 — EBIOS : valeurs métier & socle

### Que veulent dire VM1, VM2, VM3 ?

**VM = Valeur Métier** (vocabulaire EBIOS RM) : ce que l'organisation veut **vraiment** protéger — une information ou un processus, pas une machine.

| Code | Valeur métier | Bien support (ce qui la porte techniquement) |
|---|---|---|
| VM1 | Dossiers judiciaires | BDD sensible |
| VM2 | Portail public des affaires | Portail web en DMZ |
| VM3 | Échanges interservices | API interservices |

Le numéro sert juste à les **citer facilement** (« le scénario touche VM1 »).

**Gravité 1 à 4** : impact si la VM est atteinte (1 = mineur, 4 = critique). **C/I/T** = Confidentialité / Intégrité / Traçabilité (critères **DICT** : Disponibilité, Intégrité, Confidentialité, Traçabilité).

### Que veut dire « Socle ANSSI (0–3) : authentification API (1/3) · MCO/patchs (1/3) · séparation DMZ/interne (2/3) · logs centralisés (1/3) » ?

Le **socle de sécurité** = les **mesures de base** qui devraient déjà exister (référence : guide d'hygiène de l'ANSSI). Dans l'atelier 1 d'EBIOS, on évalue ce qui est en place.

Je note chaque mesure de **0 à 3** :

| Note | Signification |
|---|---|
| 0 | Absent |
| 1 | Partiel / insuffisant |
| 2 | En place mais incomplet |
| 3 | En place **et contrôlé** |

Lecture de ma ligne :

- **Authentification API 1/3** : l'Annexe 2 dit que l'API interservices est accessible sans authentification appropriée.
- **MCO/patchs 1/3** : **MCO** = *Maintien en Condition Opérationnelle* (maintenir les systèmes à jour et fonctionnels). Note basse = mises à jour non suivies (hypothèse d'audit).
- **Séparation DMZ/interne 2/3** : le double pare-feu existe (Annexe 1), mais les règles restent à vérifier.
- **Logs centralisés 1/3** : IDS/IPS présent, mais pas de SIEM mentionné → alertes probablement pas exploitées.

**Attention** : ces notes sont **mon évaluation d'auditeur** à partir du sujet. Le sujet ne donne pas de chiffres. Dis-le si on te demande d'où elles viennent.

### « Faiblesses socle → justifient les scénarios d'attaque (ateliers 3 & 4) » : d'où sortent les ateliers 3 et 4 ?

**EBIOS RM** (méthode d'analyse de risques de l'ANSSI) se déroule en **5 ateliers** :

| Atelier | Nom | Question posée |
|---|---|---|
| 1 | Cadrage et socle de sécurité | Que protège-t-on, et qu'est-ce qui est déjà en place ? |
| 2 | Sources de risque | Qui pourrait attaquer, et pourquoi ? |
| 3 | **Scénarios stratégiques** | Par quel **chemin global** (y compris partenaires) l'attaquant atteint-il la VM ? |
| 4 | **Scénarios opérationnels** | **Concrètement, techniquement**, comment fait-il ? (EE.1 → EE.4) |
| 5 | Traitement du risque | Quelles mesures, et quel risque résiduel accepte-t-on ? |

Le lien : un socle **faible** (ex. API sans auth à 1/3) rend un scénario d'attaque **vraisemblable**. C'est parce que l'API est mal protégée que le scénario « exfiltration via l'API » des ateliers 3 et 4 tient debout.

> « Mon atelier 1 révèle les faiblesses ; les ateliers 3 et 4 montrent comment un attaquant les exploite. »

---

## Slide 5 — Menaces & scénarios

### Que veulent dire SR1, SR2 ?

**SR = Source de Risque** (atelier 2 EBIOS) : **qui** pourrait attaquer.

- **SR1 — cybercriminel** : veut voler et revendre des dossiers ou faire chanter. Motivation 3/3, Ressources 3/3.
- **SR2 — insider malveillant** : un utilisateur **interne** légitime (avocat, admin) qui abuse de ses droits, ex. pour modifier un dossier.

Les notes **Motivation** et **Ressources** (1 à 3) servent à décider quelles sources on **retient**. On garde celles qui sont à la fois motivées et capables.

On associe chaque SR à un **OV** (*Objectif Visé*), ce qu'elle cherche : exfiltrer, modifier, paralyser.

### Que veulent dire EE.1, EE.2, EE.3, EE.4 ?

**EE = Événement Élémentaire** : **une étape concrète** de l'attaque dans le scénario opérationnel (atelier 4). Le guide officiel de l'ANSSI parle d'**actions élémentaires** ; ton cours les numérote EE.

Les 4 phases sont toujours dans cet ordre :

| EE | Phase | Question | Dans mon scénario |
|---|---|---|---|
| EE.1 | **Connaître** | Comment l'attaquant découvre la faille ? | Trouve la SQLi sur le champ de recherche |
| EE.2 | **Rentrer** | Comment il prend pied dans le SI ? | Pivote vers la BDD via un compte trop puissant |
| EE.3 | **Trouver** | Comment il localise ce qui l'intéresse ? | Récupère comptes et dossiers sans déclencher d'alerte |
| EE.4 | **Exploiter** | Comment il atteint son objectif ? | Exfiltre les dossiers (ou passe par l'API sans auth) |

### Que veut dire « latéralisation » ?

**Latéralisation** = **mouvement latéral** : une fois qu'il a compromis **une** machine, l'attaquant **se déplace vers d'autres machines** du réseau, en réutilisant des mots de passe ou des droits trouvés au passage.

Ici : il entre par l'app dossiers en DMZ, puis **rebondit** vers la BDD sensible ou le réseau interne. C'est ce que la **segmentation** et le **moindre privilège** doivent empêcher.

### Différence entre extraction et exfiltration ?

| | **Extraction** | **Exfiltration** |
|---|---|---|
| Quoi | **Lire / récupérer** les données depuis leur emplacement (la BDD) | **Faire sortir** les données **hors du SI**, vers l'attaquant |
| Où | À l'intérieur du SI | Du SI vers l'extérieur |
| Exemple | La SQLi fait afficher toute la table `dossiers` | Les données sont envoyées vers un serveur de l'attaquant |
| Contre-mesure | Requêtes préparées, moindre privilège | Filtrage des flux sortants, détection (SIEM), DLP |

Avec une SQLi sur une page web, les deux sont presque simultanées : les données extraites arrivent directement dans la réponse HTTP, donc chez l'attaquant.

---

## Slide 6 — Synthèse d'audit

### Que veut dire NVD dans « CVSS 3.1 (NVD) » ?

**NVD** = *National Vulnerability Database* : la **base de données publique des vulnérabilités** du **NIST** (organisme de normalisation américain). Elle référence toutes les CVE avec leur score CVSS, et propose le **calculateur officiel** que j'ai utilisé.

**CVSS** = *Common Vulnerability Scoring System* : système standard pour **noter la gravité technique** d'une faille de **0 à 10**.

### Comment fonctionne CVSS 3.1 et le calculateur ?

On répond à **8 questions** (les métriques de base). Le calculateur en déduit un score.

**Exploitabilité** — à quel point c'est facile d'attaquer :

| Métrique | Question | Valeurs |
|---|---|---|
| **AV** — Attack Vector | D'où peut-on attaquer ? | **N**etwork (Internet) · **A**djacent · **L**ocal · **P**hysique |
| **AC** — Attack Complexity | Faut-il des conditions particulières ? | **L**ow · **H**igh |
| **PR** — Privileges Required | Faut-il un compte ? | **N**one · **L**ow (simple utilisateur) · **H**igh (admin) |
| **UI** — User Interaction | Faut-il qu'une victime clique ? | **N**one · **R**equired |
| **S** — Scope | L'impact dépasse-t-il le composant attaqué ? | **U**nchanged · **C**hanged |

**Impact** — ce que l'attaquant obtient :

| Métrique | Question | Valeurs |
|---|---|---|
| **C** — Confidentialité | Peut-il lire des données ? | **N**one · **L**ow · **H**igh |
| **I** — Intégrité | Peut-il les modifier ? | N · L · H |
| **A** — Availability (disponibilité) | Peut-il faire tomber le service ? | N · L · H |

**Utilisation du calculateur** : https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator → cliquer une valeur par ligne → le **Base Score** s'affiche avec le **vecteur**, ex. `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` = **8.8**.

**Échelle** : 0 Aucune · 0.1–3.9 Faible · 4.0–6.9 Moyenne · 7.0–8.9 Élevée · 9.0–10 Critique.

**Mes 4 scores expliqués** :

| Faille | Vecteur | Score | Pourquoi |
|---|---|---|---|
| API sans auth | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N` | **9.1** Critique | Aucun compte requis, aucune victime, lecture + modification |
| SQLi app dossiers | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | **8.8** Élevée | Il faut un compte utilisateur (PR:L), mais impact total |
| XSS portail | `AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:L/A:N` | **8.2** Élevée | Une victime doit ouvrir la page (UI:R), mais le script s'exécute chez elle (S:C) |
| CSRF API employés | `AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N` | **6.5** Moyenne | Victime nécessaire, et l'attaquant modifie sans pouvoir lire |

**Important** : le CVSS mesure la faille **technique**, pas l'**enjeu métier**. C'est pour ça que la SQLi (8.8) reste priorité P1 : elle touche VM1, les dossiers judiciaires.

### Explique rapidement l'OWASP Top 10

**OWASP** = *Open Worldwide Application Security Project* : fondation à but non lucratif qui publie des références gratuites en sécurité web.

Le **Top 10** = la liste des **10 catégories de risques les plus critiques** dans les applications web. Mes slides utilisent l'édition la plus récente, **2025** (https://owasp.org/Top10/2025/) :

| Code | Catégorie | En une phrase | Dans mon sujet |
|---|---|---|---|
| **A01** | Broken Access Control | Un utilisateur accède à ce qui ne lui est pas autorisé (inclut désormais le SSRF) | **CSRF** |
| A02 | Security Misconfiguration | Mauvaise configuration (valeurs par défaut, services ouverts) | (revue FW) |
| A03 | Software Supply Chain Failures | Dépendances, outils de build ou pipeline compromis ou vulnérables | (SCA, patchs) |
| A04 | Cryptographic Failures | Données mal ou pas chiffrées | (TLS / mTLS) |
| **A05** | Injection | Du code injecté est exécuté (SQL, JavaScript…) | **SQLi, XSS** |
| A06 | Insecure Design | Faille dans la conception même | |
| **A07** | Authentication Failures | Authentification absente ou faible | **API sans auth** |
| A08 | Software or Data Integrity Failures | Code ou données utilisés sans vérifier leur intégrité | |
| A09 | Security Logging and Alerting Failures | Pas de logs ni d'alertes exploitables | (SIEM) |
| A10 | Mishandling of Exceptional Conditions | Erreurs et cas imprévus mal gérés (fuite d'infos, état instable) | |

**Ce qui change par rapport à 2021** (utile si le jury connaît l'ancienne version) :

- **Injection** descend de A03 à **A05** : la SQLi et le XSS y sont toujours ;
- deux nouvelles catégories : **A03 Software Supply Chain Failures** (chaîne d'approvisionnement logicielle) et **A10 Mishandling of Exceptional Conditions** (gestion des erreurs) ;
- le **SSRF** est intégré à **A01** ;
- **A07** est simplement renommée « Authentication Failures ».

Il existe aussi un **OWASP API Security Top 10**, spécifique aux API.

### IDS/IPS ?

Voir **slide 3** : l'IDS détecte et alerte, l'IPS détecte et bloque.

---

## Slide 8 — Plan d'action

### Que veut dire KPI ?

**KPI** = *Key Performance Indicator* = **indicateur clé de performance**. C'est un **critère mesurable** qui prouve qu'une action est réussie.

Ex. : « Auth JWT + API Gateway » → KPI « **401 sans token** » : un appel à l'API sans jeton doit renvoyer l'erreur HTTP 401 (*non autorisé*). On peut le tester objectivement.

### Que veulent dire RSSI, DPO, SOC, IAM ?

| Sigle | Signification | Rôle |
|---|---|---|
| **RSSI** | Responsable de la Sécurité des Systèmes d'Information | Pilote la sécurité SI, porte la PSSI, arbitre les risques |
| **DPO** | *Data Protection Officer* — délégué à la protection des données | Veille au respect du RGPD, contact de la CNIL, obligatoire pour une autorité publique |
| **SOC** | *Security Operations Center* | Équipe qui **surveille** les alertes 24/7 et réagit aux incidents |
| **IAM** | *Identity and Access Management* | Gestion des **identités et des droits** : comptes, rôles, MFA, départs |

### Explique TLS 1.3 / mTLS pour les API partenaires

- **TLS** (*Transport Layer Security*) = le protocole qui **chiffre** les communications (le « S » de HTTPS). Il garantit que personne ne lit ni ne modifie les données en transit, et que le **serveur** est bien celui qu'il prétend être (grâce à son certificat).
- **TLS 1.3** (2018) = la version actuelle : plus rapide, et les algorithmes faibles des anciennes versions ont été supprimés.
- **mTLS** (*mutual TLS*, TLS mutuel) = **le client présente aussi un certificat**. Le serveur vérifie donc **qui l'appelle**.

**Pourquoi pour les partenaires** : l'API interservices échange avec des partenaires externes. Avec mTLS, **seul un partenaire qui possède un certificat valide** peut même se connecter, avant toute requête. C'est une authentification forte, au niveau du transport.

KPI « **0 flux HTTP clair** » : plus aucun échange non chiffré.

### Que veut dire « échappement » ?

**Échappement** (*output encoding*) = **transformer les caractères spéciaux** avant de les afficher dans une page, pour que le navigateur les **affiche** au lieu de les **exécuter**.

Ex. : `<script>` devient `&lt;script&gt;`. L'utilisateur voit le texte `<script>` à l'écran, mais aucun code ne s'exécute.

C'est **la** correction principale du **XSS**, complétée par la **CSP** (*Content Security Policy*) : un en-tête HTTP qui dit au navigateur « n'exécute que les scripts venant de mon domaine ».

### Que veut dire SameSite ?

**SameSite** = un **attribut des cookies** qui dit au navigateur : « n'envoie ce cookie **que** si la requête vient de mon propre site ».

Valeurs : `Strict` (jamais depuis un autre site), `Lax` (seulement pour la navigation simple, ex. clic sur un lien), `None` (toujours, à éviter).

**Lien avec le CSRF** : une attaque CSRF repose sur le fait que le navigateur de la victime envoie **automatiquement** son cookie de session quand un site piégé déclenche une requête. Avec SameSite, le cookie n'est pas envoyé, donc la requête forgée échoue.

Complément : le **jeton anti-CSRF**, un code aléatoire caché dans chaque formulaire, que le serveur vérifie. Le site piégé ne peut pas le connaître.

### Explique « Mises à jour (patchs) + revue FW + segmentation »

- **Mises à jour / patchs** : installer les correctifs des éditeurs (OS, serveur web, BDD, bibliothèques). Une faille connue (CVE) non patchée est la porte d'entrée la plus simple.
- **Revue FW** : relire et **resserrer** les règles des pare-feu : n'autoriser **que** les flux nécessaires (principe du « tout est interdit sauf… »).
- **Segmentation** : découper le réseau en **zones isolées** (DMZ, applicatif, BDD, postes) pour qu'une compromission reste contenue.

### Pourquoi « 0 CVE critique Nessus · pivot bloqué » était en rouge ?

C'était un **bug du générateur**, maintenant corrigé. Le script colorait toute cellule contenant le mot « critique » comme s'il s'agissait d'un niveau CVSS. Or ici, c'est un **KPI**, pas un niveau de gravité. Seules les colonnes CVSS et Niveau sont désormais colorées.

Sens du KPI :

- **0 CVE critique Nessus** : après les patchs, un nouveau scan Nessus ne trouve plus **aucune** faille connue de niveau critique.
- **Pivot bloqué** : le test de segmentation prouve qu'on ne peut plus passer de la DMZ à la BDD sensible.

### Explique « SAST/SCA CI + WAF + SIEM (IDS/IPS) »

| Sigle | Signification | Ce que ça fait | Exemples |
|---|---|---|---|
| **SAST** | *Static Application Security Testing* | **Analyse le code source** sans l'exécuter, pour y trouver des failles (ex. SQL concaténé) | Semgrep, SonarQube |
| **SCA** | *Software Composition Analysis* | Vérifie les **bibliothèques tierces** utilisées et signale celles qui ont des CVE | Dependabot, Snyk, OWASP Dependency-Check |
| **CI** | *Continuous Integration* — intégration continue | Pipeline automatique qui teste le code **à chaque modification** | GitLab CI, GitHub Actions |
| **WAF** | *Web Application Firewall* | Pare-feu **applicatif** devant le site : bloque les requêtes malveillantes connues (SQLi, XSS) | ModSecurity, Cloudflare |
| **SIEM** | *Security Information and Event Management* | **Centralise les logs** de tous les équipements (dont l'IDS/IPS), les **corrèle** et déclenche des alertes | Splunk, Elastic, Wazuh |

**SAST/SCA en CI** = ces analyses tournent automatiquement dans le pipeline. KPI « **build bloqué si CVSS > 7** » : si une faille élevée est détectée, le code **ne peut pas être déployé**. C'est **préventif** : la faille ne revient pas.

Le **WAF** est une protection d'appoint. Il ne remplace **pas** la correction du code.

### Explique « PSSI applicative »

**PSSI** = *Politique de Sécurité des Systèmes d'Information* : le **document de référence** qui fixe les règles de sécurité de l'organisation, validé par la direction.

**PSSI applicative** = le volet dédié au **développement et aux applications**. Exemples de règles :

- requêtes préparées obligatoires ;
- authentification obligatoire sur toute API ;
- revue de code avant mise en production ;
- pas de secret (mot de passe, clé) dans le code ;
- tests SAST/SCA obligatoires.

**Bonus jury** : pour un ministère, la PSSI découle de la **PSSIE**, la PSSI de l'État.

C'est **organisationnel préventif** : la règle écrite + la **formation OWASP** des développeurs évitent que les mêmes erreurs reviennent.

---

## Slide 9 — Feuille de route CSPN

### Explique TOE et « vX »

- **TOE** = *Target of Evaluation* = **cible d'évaluation** : le **périmètre exact** qui sera évalué pour la CSPN. Ici : portail + app dossiers + API + BDD sensible. Ce qui est hors TOE n'est pas couvert par le certificat.
- **vX** = **numéro de version** (v1.0, v2.3…). La CSPN certifie **une version précise**. Après une modification importante, le certificat ne couvre plus la nouvelle version. « vX » est un espace réservé : on y mettra la version figée qui sera soumise.

### C'est quoi CSPN, ISO 27001, SMSI, SI, CESTI et « ~25 j/h » ?

- **SI** = *Système d'Information* : l'ensemble des applications, données, serveurs, réseaux (et des personnes et processus) qui gèrent l'information.
- **CSPN** = *Certification de Sécurité de Premier Niveau*, délivrée par l'**ANSSI**. Elle atteste qu'un **produit / système** résiste à un attaquant de **niveau modéré**, après une évaluation en **temps limité**. Elle comprend une analyse de conformité à la cible de sécurité et des tests d'intrusion.
- **CESTI** = *Centre d'Évaluation de la Sécurité des Technologies de l'Information* : **laboratoire agréé par l'ANSSI** qui réalise l'évaluation technique. L'ANSSI décide ensuite de délivrer ou non le certificat.
- **~25 j/h** = environ **25 jours-homme** : la charge de travail de l'évaluation (ex. 1 évaluateur pendant 25 jours, ou 2 pendant 12,5 jours). C'est l'ordre de grandeur typique d'une CSPN.
- **ISO 27001** = **norme internationale** qui certifie qu'une **organisation** gère sa sécurité de façon structurée et améliorée en continu. La certification est délivrée par un organisme accrédité (en France, l'accréditation vient du COFRAC).
- **SMSI** = *Système de Management de la Sécurité de l'Information* : ce que certifie l'ISO 27001. Ce n'est pas un logiciel, c'est **l'organisation** : politique, analyse de risques, mesures, audits internes, revue de direction, amélioration continue (cycle PDCA : Plan-Do-Check-Act).

| | CSPN | ISO 27001 |
|---|---|---|
| Certifie | Un **produit / système** (la TOE) | Une **organisation** (son SMSI) |
| Délivrée par | ANSSI (évaluation par un CESTI) | Organisme certificateur accrédité |
| Question | « Ce système résiste-t-il à une attaque ? » | « L'organisation gère-t-elle bien ses risques ? » |

> « La CSPN certifie le SI judiciaire, l'ISO 27001 certifierait le Ministère. »

### Dans le tableau, M1, M2, M3… = mois 1, mois 2 ?

**Oui.** M1 = **mois 1** après le lancement du projet, M2 = mois 2, etc. M5–M6 = mois 5 et 6. Le tout tient donc en **6 mois** (d'où la phrase de conclusion « une réalité dans 6 mois »).

### C'est quoi EBIOS, RBAC, CESTI et CSPN ?

- **EBIOS RM** = *Expression des Besoins et Identification des Objectifs de Sécurité — Risk Manager* : la **méthode officielle d'analyse de risques de l'ANSSI** (version RM de 2018), en 5 ateliers (voir slide 4). Elle produit les biens, menaces et hypothèses que je réutilise dans la **cible de sécurité** CSPN.
- **RBAC** = *Role-Based Access Control* : **contrôle d'accès par rôles**. On donne les droits à un **rôle** (juge, avocat, greffier, admin), pas à chaque personne. Un avocat ne voit que ses dossiers, seul un juge peut modifier une décision…
- **CESTI** et **CSPN** : voir juste au-dessus.

Autres sigles de la slide : **MFA** = *Multi-Factor Authentication* (mot de passe + un second facteur, ex. une application ou une clé physique).

---

## Slide 10 — Conclusion

### Explique PSSI et « SAST/SCA en CI »

- **PSSI** : voir slide 8 (politique de sécurité écrite, validée par la direction).
- **SAST/SCA en CI** : voir slide 8 (analyse automatique du code et des bibliothèques à chaque modification, avec blocage si faille élevée).

En conclusion, ce sont mes mesures **moyen terme** : elles transforment des corrections ponctuelles en **règles durables**.

### Explique les standards : OWASP ASVS, Top 10, ANSSI Hygiène, ISO 27002

| Standard | Ce que c'est | À quoi il me sert |
|---|---|---|
| **OWASP ASVS** — *Application Security Verification Standard* | Une **liste d'exigences vérifiables** pour la sécurité d'une application, en **3 niveaux** (1 = basique, 2 = applications sensibles, 3 = applications critiques) | Référentiel pour les développeurs et pour tester. Pour la Justice : **niveau 2 minimum**, 3 pour l'app dossiers |
| **OWASP Top 10** | Les 10 risques web les plus fréquents (voir slide 6) | Sensibiliser, classer les failles trouvées |
| **Guide d'hygiène informatique ANSSI** | **42 mesures** de base de sécurité (mises à jour, comptes admin, segmentation, journalisation…) | Mon **socle** de l'atelier 1 EBIOS |
| **ISO 27002** | Le **catalogue de mesures** de sécurité qui accompagne l'ISO 27001 (93 mesures dans la version 2022) | Choisir et justifier les mesures du SMSI |

Différence clé : **Top 10** = ce qu'il faut **éviter** ; **ASVS** = ce qu'il faut **vérifier** ; **Hygiène ANSSI** = le minimum vital ; **ISO 27002** = les mesures organisationnelles du SMSI.

---

## Slide 11 — Sources (chaque source expliquée)

| Source | Ce que c'est | Pourquoi je la cite |
|---|---|---|
| **Art. 323-1 Code pénal** (Légifrance) | L'article qui punit l'accès frauduleux à un système informatique | Justifie la **convention d'audit signée** |
| **Chapitre STAD 323-1 à 323-8** (Légifrance) | Tous les délits informatiques : entrave (323-2), modification de données (323-3), détention d'outils d'attaque (323-3-1)… | Montre le cadre complet. Le 323-3-1 concerne même la détention d'outils comme Burp sans motif légitime |
| **RGPD 2016/679** (EUR-Lex) | Le règlement européen sur les données personnelles | Obligation de sécuriser (art. 32) et de notifier sous 72 h (art. 33) |
| **NIS2 2022/2555** (EUR-Lex) | La directive européenne sur la cybersécurité des entités essentielles | Le Ministère y est soumis : gestion des risques + déclaration d'incidents |
| **CNIL — notifier une violation** | La page officielle de la CNIL qui explique **comment** notifier une fuite | Base de ma procédure « CNIL 72 h » (slide 8) |
| **Ministère de la Justice** (justice.gouv.fr) | Site officiel du commanditaire | Contexte de l'organisation auditée |
| **Calculateur CVSS 3.1** (NVD / NIST) | L'outil officiel de calcul des scores | Mes 4 scores sont **reproductibles** par le jury |
| **OWASP Top 10:2025** | La liste des 10 risques web majeurs (édition la plus récente) | Classement de mes failles |
| **OWASP A05:2025 Injection** | La fiche détaillée de la catégorie Injection | Référence pour la **SQLi** et le **XSS** |
| **OWASP A07:2025 Authentication Failures** | La fiche des défauts d'authentification | Référence pour l'**API sans auth** |
| **OWASP A01:2025 Broken Access Control** | La fiche des défauts de contrôle d'accès | Référence pour le **CSRF** |
| **OWASP ASVS** | Le standard de vérification de sécurité applicative | Mon **standard cible** en conclusion |
| **ANSSI — certification CSPN** (cyber.gouv.fr) | La page officielle de l'ANSSI sur la CSPN | Référence pour la démarche CSPN et le rôle du CESTI |

> « Toutes mes affirmations sont sourcées : le droit sur Légifrance et EUR-Lex, les scores sur le calculateur NVD, les failles sur l'OWASP, la CSPN sur le site de l'ANSSI. »
