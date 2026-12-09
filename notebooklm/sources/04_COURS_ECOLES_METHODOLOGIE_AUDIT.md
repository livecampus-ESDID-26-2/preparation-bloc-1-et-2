# SOURCE 04 — Cours de référence : Méthodologie d'Audit (Chapitres 0 à 5)

---

# Cours de référence 01 — Méthodologie d'Audit (Chapitres 0 à 5)

> Cours complet intégré au dossier de préparation (autonome le jour J) : préparation, exécution, analyse/rapport, bonnes pratiques ANSSI, documents/livrables, Nessus et Burp Suite.

---

# Méthodologie d'Audit

## Organisation générale du cours – Méthodologie d'Audit

### Objectifs pédagogiques

- Connaître les étapes clés d'un audit technique de sécurité informatique, de la préparation à la réalisation du rapport final
- Comprendre les différentes méthodes d'audit, incluant les tests d'intrusion et les scans de vulnérabilités
- Appliquer les bonnes pratiques de l'ANSSI pour assurer la sécurité des systèmes d'information
- Savoir préparer les documents nécessaires à un audit de sécurité, incluant les fiches de préparation et les rapports de vulnérabilités
- Analyser et prioriser les risques identifiés lors d'un audit technique en se basant sur leur impact potentiel
- Comprendre le fonctionnement des outils d'audit, tels que Nessus et Burp Suite, pour identifier et exploiter les vulnérabilités
- Rédiger un rapport d'audit complet et structuré, incluant des recommandations alignées sur les référentiels de sécurité

### Plan du cours

#### Chapitre 1 – Introduction et préparation d'un audit

- **A** – Définition et objectifs d'un audit technique de sécurité
- **B** – Types d'audits : internes, externes, de conformité
- **C** – Cadre réglementaire : normes et législations en vigueur
- **D** – Rôle de l'ANSSI et importance des bonnes pratiques
- **E** – Présentation des étapes clés d'un audit
- **F** – Définition du périmètre de l'audit
- **G** – Choix des méthodes d'audit
- **H** – Planification de l'audit
- **I** – Communication avec les parties prenantes
- **J** – En conclusion
- Quiz 1 et Mini-cas 1

#### Chapitre 2 – Exécution de l'audit technique

- **A** – Collecte des informations
- **B** – Techniques de reconnaissance : passives et actives
- **C** – Cartographie du réseau et des systèmes
- **D** – Analyse des vulnérabilités
- **E** – Tests d'exploitation des vulnérabilités
- **F** – Documentation des constatations
- **G** – En conclusion
- Quiz 2 et Mini-cas 2

#### Chapitre 3 – Analyse des résultats et recommandations

- **A** – Analyse des résultats de l'audit
- **B** – Priorisation des risques selon leur impact
- **C** – Corrélation avec les bonnes pratiques de l'ANSSI
- **D** – Établissement des recommandations
- **E** – Proposition de mesures correctives
- **F** – Alignement avec les référentiels de sécurité (ISO/ANSSI)
- **G** – Réalisation du rapport final d'audit
- **H** – En conclusion
- Quiz 3 et Mini-cas 3

#### Chapitre 4 – Bonnes pratiques ANSSI pour les audits techniques

- **A** – Présentation des guides de l'ANSSI
- **B** – Recommandations de l'ANSSI
- **C** – Application des bonnes pratiques lors de l'audit
- **D** – Sensibilisation à la cybersécurité selon l'ANSSI
- **E** – En conclusion
- Quiz 4 et Mini-cas 4

#### Chapitre 5 – Documents et livrables à préparer

- **A** – Fiches de préparation d'audit
- **B** – Check-list de pré-audit
- **C** – Modèles de planification et d'organisation
- **D** – Modèles de rapports de vulnérabilités
- **E** – Guide de rédaction du rapport final
- **F** – Exemples de documentation ANSSI
- **G** – Étude de cas
- **H** – Outils d'audit : Nessus et Burp Suite
- **I** – En conclusion
- Quiz 5 et Mini-cas 5

---

# Méthodologie d'Audit

## Chapitre 1 – Introduction et préparation d'un audit technique de sécurité

### Objectifs

- Comprendre ce qu'est un audit technique de sécurité et ses finalités.
- Identifier les différents types d'audits techniques et leurs contextes d'application.
- Connaître le cadre réglementaire et normatif encadrant les audits de sécurité.
- Comprendre le rôle de l'ANSSI et l'importance des bonnes pratiques.
- Maîtriser les étapes préparatoires essentielles à la réussite d'un audit.
- Savoir définir un périmètre d'audit pertinent et réaliste.
- Choisir les méthodes d'audit adaptées au contexte et aux objectifs.
- Structurer et planifier efficacement un audit technique.
- Organiser une communication claire avec l'ensemble des parties prenantes.

### En résumé

L'audit technique de sécurité constitue l'un des outils majeurs d'évaluation du niveau réel de protection d'un système d'information. Il ne s'agit pas d'une simple recherche de vulnérabilités, mais d'une démarche **méthodique, encadrée et documentée** visant à mesurer les risques, évaluer les contrôles existants et proposer des axes d'amélioration concrets.

### A – Définition et objectifs d'un audit technique de sécurité

Un audit technique de sécurité est une **évaluation approfondie et structurée** des mécanismes techniques de protection d'un système d'information.

Les objectifs principaux d'un audit technique sont :

- Identifier les vulnérabilités exploitables par un attaquant.
- Évaluer le niveau de maturité de la sécurité technique.
- Mesurer l'exposition aux risques internes et externes.
- Vérifier l'efficacité réelle des dispositifs de sécurité en place.
- Apporter une vision objective et factuelle de l'état de sécurité.
- Fournir des recommandations techniques réalistes et priorisées.

### B – Types d'audits : internes, externes, de conformité

Les audits techniques se déclinent en plusieurs catégories selon leur objectif, leur périmètre et leur commanditaire.

- **Audit interne :** réalisé par des équipes appartenant à l'organisation.
- **Audit externe :** confié à un prestataire indépendant.
- **Audit de conformité :** vise à vérifier le respect d'exigences précises issues de normes, de lois ou de référentiels.

Ces différents types d'audits peuvent être **complémentaires** et s'inscrire dans une démarche globale de gouvernance de la sécurité.

### C – Cadre réglementaire : normes et législations en vigueur

L'audit technique de sécurité s'inscrit dans un environnement réglementaire et normatif structurant, qui définit les exigences minimales attendues.

- **ISO/IEC 27001 et 27002 :** cadre de référence pour la mise en place d'un système de management de la sécurité de l'information (SMSI) et des mesures de sécurité associées.
- **RGPD :** obligations fortes en matière de protection des données personnelles, incluant la sécurité des traitements, la gestion des accès et la traçabilité.
- **Directives européennes NIS et NIS2 :** renforcent les exigences de cybersécurité pour les opérateurs de services essentiels et les entités importantes.

### D – Rôle de l'ANSSI et importance des bonnes pratiques

L'ANSSI occupe un rôle central dans l'écosystème de la cybersécurité en France. Elle **définit, diffuse et promeut** des bonnes pratiques destinées à renforcer la sécurité des systèmes d'information.

Ses publications couvrent de nombreux domaines : hygiène informatique, administration sécurisée, gestion des incidents, sécurité des architectures, audits et contrôles.

L'intégration des bonnes pratiques ANSSI garantit une approche **pragmatique, réaliste et adaptée** aux contraintes opérationnelles.

> **Exemple concret :** analyse des politiques de gestion des comptes et des mots de passe au regard des recommandations ANSSI.

### E – Présentation des étapes clés d'un audit

Un audit technique de sécurité suit une démarche **séquentielle et structurée** :

1. **Préparation et cadrage :** définir les objectifs, le périmètre et les contraintes.
2. **Collecte d'informations :** comprendre l'architecture, les technologies utilisées et les flux.
3. **Analyse et tests techniques :** identifier les vulnérabilités et en mesurer l'exploitabilité.
4. **Analyse des résultats :** évaluer les risques et leurs impacts.
5. **Rapport et restitution :** rédaction d'un rapport détaillé et restitution auprès des parties prenantes.

Chaque étape conditionne la qualité globale de l'audit.

### F – Définition du périmètre de l'audit

Le périmètre d'audit définit précisément **ce qui est audité et ce qui ne l'est pas**. Il constitue un élément critique tant sur le plan technique que juridique.

- Un périmètre clair permet d'éviter les zones d'ombre, les malentendus et les dépassements non maîtrisés.
- Il peut inclure des applications, des infrastructures réseau, des systèmes, des environnements cloud ou des composants spécifiques.
- Le périmètre doit être **validé formellement** avant le démarrage de l'audit.

### G – Choix des méthodes d'audit

Le choix des méthodes d'audit constitue une décision structurante qui conditionne la profondeur des analyses, la pertinence des résultats et la crédibilité des conclusions.

#### Facteurs de choix

- Les objectifs de l'audit (évaluation globale, recherche de failles critiques, conformité).
- Le niveau de maturité de la sécurité de l'organisation.
- Les contraintes de temps, de budget et de disponibilité des équipes.
- Le niveau de risque accepté par l'organisation.
- Le contexte juridique et contractuel.

#### Approches méthodologiques

- **Boîte noire :** auditer le système sans aucune information préalable.
- **Boîte grise :** repose sur une connaissance partielle du système.
- **Boîte blanche :** s'appuie sur une connaissance complète du système, incluant l'architecture détaillée, les configurations et parfois le code source.

#### Méthodes complémentaires

- Revue de configuration des systèmes et équipements réseau.
- Analyse de code source ou de composants applicatifs.
- Tests d'intrusion ciblés.
- Analyse des journaux et mécanismes de traçabilité.

Le choix méthodologique doit être **formalisé et validé en amont** de l'audit afin d'éviter toute ambiguïté sur la portée et les limites des tests réalisés.

### H – Planification de l'audit

Les éléments essentiels de la planification sont :

- Définir un calendrier réaliste couvrant l'ensemble des phases de l'audit.
- Identifier les acteurs impliqués et préciser leurs rôles.
- Prendre en compte les contraintes métiers et techniques.
- Déterminer les plages horaires autorisées pour les tests.
- Fixer des jalons de suivi afin de piloter l'avancement.

Une planification maîtrisée contribue à sécuriser le déroulement de l'audit et à éviter les interruptions de service.

### I – Communication avec les parties prenantes

#### Parties prenantes concernées

- La direction et les décideurs.
- Les responsables sécurité et informatiques.
- Les équipes techniques et opérationnelles.

#### Supports de communication

La communication doit être claire et adaptée à chaque public. Elle s'appuie notamment sur :

- Une **réunion de lancement** présentant les objectifs, le périmètre et la méthodologie.
- Des **échanges réguliers** pendant l'audit pour suivre l'avancement.
- Une **restitution finale** structurée des constats et recommandations.

### Conclusion

La phase de préparation d'un audit technique de sécurité constitue un levier déterminant pour la qualité et la crédibilité de l'ensemble de la démarche.

Une définition claire des objectifs, un périmètre maîtrisé, des méthodes adaptées et une planification rigoureuse permettent de sécuriser le déroulement de l'audit et d'en maximiser la valeur ajoutée. Elle conditionne la qualité des analyses, la pertinence des recommandations et la valeur ajoutée du rapport final.

Une démarche méthodique, alignée sur les bonnes pratiques et encadrée par une communication efficace, est indispensable pour garantir le succès de l'audit et contribuer durablement à l'amélioration de la sécurité des systèmes d'information.

---

# Méthodologie d'Audit

## Chapitre 2 – Exécution de l'audit technique

### Objectifs

- Comprendre les enjeux et les objectifs de la phase d'exécution d'un audit technique de sécurité.
- Maîtriser les méthodes de collecte d'informations nécessaires à l'audit.
- Distinguer les techniques de reconnaissance passives et actives.
- Savoir cartographier un réseau et des systèmes d'information.
- Comprendre les principes d'analyse des vulnérabilités.
- Appréhender les tests d'exploitation des vulnérabilités et leurs limites.
- Structurer et formaliser la documentation des constatations techniques.

### En résumé

La phase d'exécution constitue le **cœur opérationnel** de l'audit technique de sécurité. Elle regroupe l'ensemble des actions permettant de collecter des informations, d'analyser les systèmes, d'identifier les vulnérabilités et d'en évaluer l'exploitabilité.

Les résultats produits lors de l'exécution conditionnent directement la qualité de l'analyse des risques et la pertinence des recommandations formulées à l'issue de l'audit.

### A – Collecte des informations

La collecte des informations constitue le **point de départ opérationnel** de l'exécution de l'audit technique.

Les sources d'information peuvent être multiples :

- Documentation technique existante (architectures, schémas, procédures).
- Entretiens avec les équipes techniques et responsables des systèmes.
- Analyse des configurations des systèmes, applications et équipements réseau.
- Observation directe des services exposés et des comportements des systèmes.

La collecte doit être **rigoureuse, structurée et strictement conforme au périmètre défini**.

### B – Techniques de reconnaissance : passives et actives

#### Reconnaissance passive

La reconnaissance passive consiste à collecter des informations **sans interaction directe** avec les systèmes ciblés. Elle repose sur l'analyse de données accessibles publiquement ou indirectement.

Ses caractéristiques principales sont :

- Absence d'impact sur les systèmes audités.
- Faible risque de détection.
- Vision globale mais parfois partielle de l'environnement.

#### Reconnaissance active

La reconnaissance active implique des **interactions directes** avec les systèmes, telles que des requêtes réseau ou des interrogations de services.

Elle permet :

- D'identifier précisément les services exposés.
- De détecter des versions logicielles et configurations.
- D'affiner la compréhension technique de l'environnement.

Ces deux approches sont **complémentaires** et doivent être utilisées de manière **maîtrisée, documentée et autorisée**.

### C – Cartographie du réseau et des systèmes

La cartographie vise à représenter de manière **structurée et intelligible** l'architecture du système d'information audité. Elle constitue un support fondamental pour l'analyse des vulnérabilités.

Elle permet d'identifier clairement :

- Les équipements réseau (routeurs, pare-feu, commutateurs).
- Les serveurs et services hébergés.
- Les relations entre les composants.
- Les flux de données internes et externes.
- Les points d'exposition vers l'extérieur.

Elle sert également de **support de communication et de justification** des constats dans le rapport final.

### D – Analyse des vulnérabilités

Les vulnérabilités peuvent concerner :

- Des erreurs ou insuffisances de configuration.
- Des logiciels obsolètes ou non corrigés.
- Des mécanismes d'authentification faibles.
- Des contrôles d'accès mal implémentés.
- Des failles applicatives connues ou spécifiques.

L'objectif est de **distinguer les vulnérabilités théoriques des risques réels**.

### E – Tests d'exploitation des vulnérabilités

Ces tests ont pour objectifs :

- Confirmer l'exploitabilité d'une vulnérabilité.
- Mesurer l'impact potentiel sur la confidentialité, l'intégrité et la disponibilité.
- Hiérarchiser les vulnérabilités selon leur gravité réelle.

Les tests d'exploitation doivent être **strictement encadrés** :

- Respect du périmètre autorisé.
- Absence de dégradation des systèmes.
- Interdiction de toute compromission durable.

Ils ne visent pas à démontrer une intrusion complète, mais à **évaluer le niveau de risque associé**.

### F – Documentation des constatations

Chaque constatation doit être :

- Claire, précise et factuelle.
- Appuyée par des preuves techniques.
- Localisée dans le périmètre audité.
- Associée à un niveau de gravité.

Une documentation de qualité permet :

- Une compréhension claire des problèmes identifiés.
- Une traçabilité des analyses réalisées.
- Une exploitation efficace par les équipes techniques.

Elle garantit également la **crédibilité de l'audit** et la **valeur opérationnelle des recommandations** qui en découleront.

### En conclusion

La phase d'exécution de l'audit technique transforme les orientations définies lors de la préparation en analyses concrètes et mesurables.

Elle requiert une approche méthodique, un strict respect du périmètre et une expertise technique solide.

La qualité des résultats produits dépend directement de la rigueur appliquée à chaque étape, depuis la collecte des informations jusqu'à la documentation des constatations, conditionnant ainsi la valeur globale de l'audit.

---

# Méthodologie d'Audit

## Chapitre 3 – Analyse des résultats et recommandations

### Objectifs

- Comprendre les enjeux de l'analyse des résultats d'un audit technique de sécurité.
- Savoir interpréter les constats techniques issus de la phase d'exécution.
- Maîtriser les principes de priorisation des risques selon leur impact.
- Mettre en relation les constats avec les bonnes pratiques de l'ANSSI.
- Être capable d'établir des recommandations claires et exploitables.
- Proposer des mesures correctives adaptées au contexte de l'organisation.
- Aligner les conclusions de l'audit avec les référentiels de sécurité reconnus.
- Comprendre la structure et les objectifs du rapport final d'audit.

### En résumé

La phase d'analyse des résultats et de formulation des recommandations constitue une **étape déterminante** de l'audit technique de sécurité.

Elle permet de transformer des constats techniques bruts en **décisions éclairées, compréhensibles et exploitables** par les parties prenantes.

Ce chapitre aborde les méthodes d'analyse des résultats, la priorisation des risques, l'alignement avec les bonnes pratiques de l'ANSSI et les référentiels de sécurité, ainsi que la construction de recommandations et de mesures correctives. Il se conclut par la présentation des principes de réalisation du rapport final d'audit.

### A – Analyse des résultats de l'audit

L'analyse des résultats consiste à exploiter l'ensemble des constatations issues de la phase d'exécution afin d'en comprendre la **portée réelle**.

L'analyse doit permettre de :

- Identifier les vulnérabilités réellement exploitables.
- Comprendre les scénarios d'attaque possibles.
- Déterminer les causes profondes des faiblesses observées.
- Mettre en évidence les liens entre différentes vulnérabilités.

Cette phase nécessite une **expertise technique**, mais également une **compréhension des enjeux métiers** afin d'éviter des conclusions déconnectées de la réalité opérationnelle.

### B – Priorisation des risques selon leur impact

La priorisation repose généralement sur plusieurs critères :

- La criticité des actifs concernés.
- L'impact potentiel sur la confidentialité, l'intégrité et la disponibilité.
- La facilité d'exploitation de la vulnérabilité.
- Le niveau d'exposition du système.
- Les conséquences métiers, juridiques ou financières.

Cette hiérarchisation permet de **concentrer les efforts sur les risques les plus critiques** et d'éviter une dispersion des ressources.

### C – Corrélation avec les bonnes pratiques de l'ANSSI

Cette mise en relation permet de :

- Justifier les constats de manière objective.
- Évaluer le niveau de maturité de la sécurité.
- Identifier les écarts par rapport aux recommandations nationales.
- Renforcer la crédibilité des conclusions de l'audit.

Les guides de l'ANSSI servent ainsi de **socle méthodologique** pour interpréter et qualifier les résultats.

### D – Établissement des recommandations

Une recommandation efficace doit être :

- Claire et compréhensible par les équipes concernées.
- Directement liée à un constat identifié.
- Priorisée en fonction du niveau de risque.
- Réaliste au regard des contraintes existantes.

L'objectif n'est pas de produire une liste théorique de bonnes pratiques, mais de **proposer des actions concrètes et applicables**.

### E – Proposition de mesures correctives

Les mesures correctives peuvent inclure :

- La correction de configurations non sécurisées.
- La mise à jour ou le remplacement de composants vulnérables.
- Le renforcement des mécanismes d'authentification et de contrôle d'accès.
- L'amélioration des procédures internes.

Ces mesures doivent être **proportionnées au niveau de risque** et **planifiées dans le temps** afin d'en assurer la mise en œuvre effective.

### F – Alignement avec les référentiels de sécurité (ISO 27001, ANSSI)

Cet alignement permet de :

- Structurer les recommandations selon des cadres reconnus.
- Faciliter la conformité réglementaire et normative.
- Préparer ou renforcer une démarche de certification.
- Assurer une cohérence entre sécurité technique et organisationnelle.

Les référentiels tels qu'**ISO 27001** et les publications de l'**ANSSI** offrent un **langage commun** entre auditeurs, directions et équipes techniques.

### G – Réalisation du rapport final d'audit

Le rapport final d'audit constitue le **livrable principal** de la mission. Il synthétise l'ensemble des travaux réalisés et formalise les résultats de manière exploitable.

Un rapport d'audit de qualité doit :

- Présenter le contexte, le périmètre et la méthodologie.
- Décrire les constats de manière factuelle et structurée.
- Hiérarchiser les risques identifiés.
- Formuler des recommandations claires et priorisées.

Le rapport doit être compréhensible par des publics aux niveaux techniques variés et servir de base à la **prise de décision** et au **pilotage des actions correctives**.

### En conclusion

La phase d'analyse des résultats et de formulation des recommandations constitue le **point de bascule** entre l'évaluation technique et la prise de décision. Elle permet de transformer des constats parfois complexes ou bruts en éléments compréhensibles, hiérarchisés et exploitables par l'organisation.

Les recommandations et mesures correctives proposées doivent permettre non seulement de corriger les faiblesses identifiées, mais aussi d'inscrire l'organisation dans une démarche durable d'amélioration de sa posture de sécurité.

Le rapport final devient alors un véritable **outil de pilotage et de gouvernance** de la sécurité du système d'information.

---

# Méthodologie d'Audit

## Chapitre 4 – Bonnes pratiques ANSSI pour les audits techniques

### Objectifs

- Comprendre le rôle des guides et référentiels publiés par l'ANSSI.
- Identifier les principales recommandations de l'ANSSI applicables aux audits techniques.
- Savoir intégrer les bonnes pratiques ANSSI dans la conduite d'un audit.
- Appréhender l'importance de la sensibilisation à la cybersécurité selon l'ANSSI.

### En résumé

Les bonnes pratiques définies par l'ANSSI constituent une **référence majeure** pour la conduite des audits techniques de sécurité en France.

Ce chapitre présente les principaux guides de l'ANSSI, leurs recommandations clés, leur application concrète lors des audits techniques et l'importance de la sensibilisation à la cybersécurité dans une démarche globale de sécurité.

### A – Présentation des guides de l'ANSSI

L'ANSSI publie un ensemble de guides, de référentiels et de recommandations destinés à accompagner les organisations dans la sécurisation de leurs systèmes d'information. Ces documents constituent une **référence centrale** pour les audits techniques de sécurité en France.

Les guides de l'ANSSI ont pour objectifs principaux :

- Fournir un cadre méthodologique reconnu et homogène.
- Définir des pratiques de sécurité éprouvées et réalistes.
- Aider à l'évaluation du niveau de maturité de la sécurité.
- Servir de base de comparaison lors des audits techniques.

Parmi les publications les plus utilisées lors des audits techniques figurent notamment :

- Le **guide d'hygiène informatique**, qui définit les mesures de base indispensables.
- Les **guides d'administration sécurisée** des systèmes et réseaux.
- Les **recommandations relatives à la gestion des accès et des identités**.
- Les **guides sur la sécurisation des architectures** et des environnements sensibles.
- Les **documents méthodologiques** liés aux audits et contrôles de sécurité.

Ces guides ne sont pas des normes obligatoires, mais des **références fortement recommandées**, reconnues par les acteurs publics et privés. Leur utilisation lors d'un audit renforce la crédibilité des analyses et facilite l'acceptation des conclusions par les parties prenantes.

### B – Recommandations de l'ANSSI

Les recommandations de l'ANSSI définissent des **mesures concrètes** visant à réduire les risques de sécurité et à renforcer la résilience des systèmes d'information. Elles couvrent l'ensemble des dimensions de la cybersécurité.

Elles portent notamment sur :

- La gestion des accès et des identités.
- La sécurisation des systèmes et des configurations.
- La segmentation des réseaux et la maîtrise des flux.
- La gestion des mises à jour et des correctifs.
- La journalisation, la supervision et la détection d'incidents.
- La protection des données sensibles.

Ces recommandations reposent sur des **principes clés** :

- **Principe du moindre privilège.**
- **Défense en profondeur.**
- **Séparation des responsabilités.**
- **Traçabilité des actions.**

Dans le cadre d'un audit technique, ces recommandations servent de **points de contrôle** permettant d'évaluer les écarts entre les pratiques observées et les pratiques attendues. Elles constituent également un **socle objectif** pour formuler des recommandations et des mesures correctives adaptées.

### C – Application des bonnes pratiques lors de l'audit

#### Lors de l'analyse des résultats

Les bonnes pratiques de l'ANSSI permettent de :

- Qualifier les vulnérabilités identifiées.
- Évaluer la gravité réelle des faiblesses observées.
- Mettre en évidence les écarts par rapport aux pratiques recommandées.

#### Lors de la formulation des recommandations

Elles servent à :

- Justifier les actions proposées de manière objective.
- Proposer des mesures cohérentes avec les référentiels reconnus.
- Faciliter la compréhension des enjeux par la direction.

### D – Sensibilisation à la cybersécurité selon l'ANSSI

La sensibilisation vise à :

- Développer une culture de sécurité au sein de l'organisation.
- Réduire les risques liés aux erreurs humaines.
- Améliorer la détection et la réaction face aux incidents.
- Favoriser l'adhésion aux règles et procédures de sécurité.

L'ANSSI recommande des **actions adaptées aux différents publics** :

- **Sensibilisation générale** pour l'ensemble des utilisateurs.
- **Formation ciblée** pour les équipes techniques et administrateurs.
- **Actions spécifiques** pour les décideurs et managers.

### En conclusion

Les bonnes pratiques de l'ANSSI constituent un socle de référence incontournable pour la conduite des audits techniques de sécurité. Elles permettent d'ancrer l'analyse des systèmes d'information dans un cadre reconnu, structuré et partagé par l'ensemble des acteurs de la cybersécurité en France.

Enfin, en associant mesures techniques et actions de sensibilisation, l'ANSSI promeut une **vision durable de la cybersécurité**, où la protection du système d'information repose autant sur les outils que sur les pratiques et les comportements. L'audit technique devient ainsi un levier structurant d'amélioration continue de la posture de sécurité de l'organisation.

---

# Méthodologie d'Audit

## Chapitre 5 – Documents et livrables à préparer

### Objectifs

- Comprendre l'importance des documents et livrables dans un audit technique de sécurité.
- Identifier les principaux documents nécessaires à la préparation et à la conduite d'un audit.
- Structurer les livrables afin d'assurer leur lisibilité et leur exploitabilité.
- Comprendre le rôle des modèles et guides dans la professionnalisation des audits.
- Identifier et comprendre le fonctionnement des outils couramment utilisés pour la réalisation des audits techniques.

### En résumé

Les documents et livrables constituent la **colonne vertébrale** d'un audit technique de sécurité. Ils permettent d'encadrer la mission, d'assurer la traçabilité des actions réalisées, de structurer les constats et de transformer des analyses techniques en décisions exploitables.

Ce chapitre présente l'ensemble des documents indispensables à la préparation, à l'exécution et à la restitution d'un audit technique, ainsi que leur rôle dans la professionnalisation de la démarche d'audit.

### A – Fiches de préparation d'audit

Les fiches de préparation d'audit permettent de **cadrer formellement la mission** avant le lancement des travaux techniques. Elles servent de document de référence partagé entre l'auditeur et l'organisation auditée.

Elles contiennent notamment :

- Le contexte général de l'audit.
- Les objectifs poursuivis.
- Le périmètre technique et organisationnel.
- Les contraintes identifiées.
- Les méthodes d'audit retenues.
- Les interlocuteurs clés.

Ces fiches permettent de limiter les ambiguïtés, de sécuriser juridiquement la mission et de garantir un alignement clair entre attentes et travaux réalisés.

#### Exemple de fiche de préparation d'audit technique de sécurité

1. **Informations générales :** nom de l'organisation auditée, type d'organisation (entreprise, collectivité, établissement public, etc.), date de l'audit, auditeur / prestataire, contact principal côté organisation.
2. **Contexte de l'audit :** motif de l'audit (préventif, réglementaire, incident, certification, etc.), enjeux de sécurité identifiés, contraintes particulières (activité critique, disponibilité, délais).
3. **Objectifs de l'audit :** évaluer le niveau de sécurité technique du SI, identifier les vulnérabilités exploitables, mesurer l'exposition aux risques de cybersécurité, fournir des recommandations techniques priorisées.
4. **Périmètre de l'audit :**
   - *Inclus :* applications auditées, systèmes et serveurs concernés, équipements réseau concernés, environnements (production, préproduction, etc.).
   - *Exclus :* éléments explicitement hors audit.
5. **Méthodes d'audit retenues :** type d'audit (boîte noire, grise, blanche), techniques autorisées (scan, tests manuels, exploitation contrôlée), outils prévus (ex. Nessus, Burp Suite).
6. **Contraintes et règles à respecter :** plages horaires autorisées pour les tests, limitations techniques ou opérationnelles, interdictions spécifiques (déni de service, exploitation destructive, etc.).
7. **Planification prévisionnelle :** date de démarrage, durée estimée, jalons principaux (phase de collecte, phase d'analyse, phase de restitution).
8. **Communication et validation :** modalités de communication pendant l'audit, fréquence des points de suivi, modalités de restitution finale.
9. **Validation :** nom et signature du responsable côté organisation, nom et signature de l'auditeur, date de validation.

### B – Check-list de pré-audit

La check-list de pré-audit vise à vérifier que **toutes les conditions nécessaires au bon déroulement de l'audit** sont réunies avant le démarrage effectif.

Elle permet notamment de contrôler :

- La validation du périmètre d'audit.
- La disponibilité des accès nécessaires.
- La présence de la documentation technique.
- La disponibilité des équipes concernées.
- La validation des plages horaires de tests.

L'utilisation d'une check-list réduit les risques de blocage, d'imprévus et de retards lors de la phase d'exécution.

### C – Modèles de planification et d'organisation

Les modèles de planification et d'organisation structurent le déroulement de l'audit dans le temps. Ils constituent des **outils de pilotage essentiels**.

Ils permettent de :

- Définir les différentes phases de l'audit.
- Planifier les interventions techniques.
- Identifier les jalons intermédiaires.
- Répartir les responsabilités.
- Anticiper les contraintes opérationnelles.

Une planification formalisée contribue à la maîtrise des délais et à la coordination efficace des acteurs impliqués.

### D – Modèles de rapports de vulnérabilités

Les modèles de rapports de vulnérabilités permettent de formaliser les constats techniques de manière **homogène et exploitable**.

Chaque rapport de vulnérabilité doit inclure :

- Une description claire de la vulnérabilité.
- Les systèmes ou composants concernés.
- Les preuves techniques associées.
- L'impact potentiel.
- Le niveau de gravité ou de risque.

Ces modèles facilitent la compréhension des constats par les équipes techniques et servent de base à la priorisation des actions correctives.

### E – Guide de rédaction du rapport final

Le guide de rédaction du rapport final permet de garantir :

- Une structure claire et cohérente.
- Une distinction entre constats, risques et recommandations.
- Une lisibilité adaptée à des publics variés.
- Une hiérarchisation explicite des enjeux.

Un rapport final bien rédigé est un **outil de décision et de pilotage**, et non un simple document technique.

### F – Exemples de documentation ANSSI

La documentation publiée par l'ANSSI constitue une référence précieuse pour structurer les livrables d'audit technique.

Elle permet notamment de :

- S'appuyer sur des cadres reconnus.
- Harmoniser la présentation des constats.
- Justifier les recommandations formulées.
- Renforcer la crédibilité des livrables.

L'utilisation de ces documents facilite également l'adhésion des parties prenantes aux conclusions de l'audit.

### G – Étude de cas

L'étude de cas ancre les notions théoriques dans une réalité opérationnelle. Elle vise à montrer :

- Comment les documents sont préparés.
- Comment ils sont utilisés tout au long de l'audit.
- Comment ils facilitent l'analyse et la restitution.
- Comment ils soutiennent la prise de décision.

### H – Outils d'audit : Nessus et Burp Suite

Les outils d'audit techniques jouent un rôle central en permettant d'automatiser certaines analyses et d'identifier rapidement des faiblesses potentielles. Ils ne remplacent pas l'expertise de l'auditeur, mais constituent des supports indispensables pour gagner en efficacité, en couverture et en fiabilité.

#### Nessus

**Nessus** est un outil de détection de vulnérabilités orienté **systèmes, réseaux et infrastructures**. Il analyse automatiquement un large périmètre technique afin d'identifier des failles connues ou des configurations non sécurisées.

Il est principalement utilisé pour :

- Identifier des vulnérabilités connues sur les systèmes et services.
- Détecter des versions logicielles obsolètes ou non corrigées.
- Analyser les configurations des systèmes et équipements réseau.
- Évaluer l'exposition globale d'un environnement technique.
- Générer des rapports techniques détaillés facilitant l'analyse.

#### Burp Suite

**Burp Suite** est un outil dédié à l'audit de la **sécurité des applications web**. Il permet d'analyser finement les échanges entre le navigateur et l'application, et d'identifier des failles applicatives souvent invisibles aux outils de scan génériques.

Il est utilisé pour :

- Intercepter et analyser les requêtes et réponses HTTP et HTTPS.
- Identifier des failles applicatives telles que les injections, faiblesses d'authentification ou de gestion de session.
- Tester la logique applicative et les contrôles de sécurité.
- Manipuler manuellement les paramètres pour évaluer leur robustesse.
- Reproduire et démontrer des scénarios d'exploitation réalistes.

#### Complémentarité et encadrement

Dans un audit technique complet, ces outils sont **complémentaires** :

- **Nessus** offre une vision globale et automatisée de l'infrastructure.
- **Burp Suite** permet une analyse approfondie et ciblée des applications web.

Leur utilisation doit toujours respecter le périmètre autorisé, les contraintes opérationnelles et les règles définies lors de la préparation. Les résultats obtenus doivent être contextualisés, validés et intégrés dans une démarche méthodique afin de produire des constats exploitables et des recommandations pertinentes.

### En conclusion

Les documents et livrables produits tout au long d'un audit technique de sécurité constituent bien plus que de simples supports administratifs. Ils structurent la démarche d'audit, garantissent la traçabilité des analyses réalisées et assurent la compréhension et l'exploitation des résultats par l'ensemble des parties prenantes.

Les outils techniques tels que Nessus et Burp Suite viennent compléter cette démarche documentaire en apportant des capacités d'analyse puissantes, à condition d'être utilisés de manière maîtrisée et contextualisée. La qualité des livrables produits conditionne directement la valeur ajoutée de l'audit et sa capacité à servir de véritable outil de pilotage de la sécurité du système d'information.
