# Extrait brut — esdid262bloc2sujet1.pdf

Pages: 6

## Page 1

 
 
Sujet 1 | Bloc 2 Mettre en place une politique de 
sécurisation des applications  
 
 
Contexte : 
Vous êtes consultant en cyber sécurité pour l’entreprise SecureDev, spécialisée dans le 
développement d’applications web et mobiles. L'entreprise a récemment été auditée en matière de 
sécurité, révélant des failles majeures dans ses processus de développement. Votre mission est de 
proposer un support de formation à destination des développeurs. Vous pourrez vous appuyer sur les 
différents éléments mis à votre disposition en annexe : 
●​
Résultats d’une enquête pour connaître le niveau de chacun des collaborateurs, 
●​
Cartographie des applications du SI, 
●​
Rapport d’audit de sécurité simplifié. 
 
Sujet : 
Proposez un support de formation à destination des développeurs de l’entreprise en vous basant sur 
l’analyse et la remédiation des failles identifiées, puis en soumettant une stratégie à plus long terme 
pour éviter qu’elles ne réapparaissent. 
Le support de formation devra être clair, concis et justifié par des arguments techniques et 
organisationnels, il devra correspondre aux spécificités de la société SecureDev et contenir les points 
suivants : 
- Rappel des objectifs de sécurité de l’entreprise 
- Principaux protocoles de développement du référentiel “développeur sécurité” 
- Résolution des dernières failles connues 
- Outils permettant d’automatiser les tests de sécurité à chaque étape d’un projet 
- Proposition de planning détaillant les thématiques et objectifs des ateliers à venir 
Vous êtes libre d’utiliser des schémas ou diagrammes pour illustrer certaines parties.  
Vous vous appuierez sur ce support pour faire votre présentation orale devant le jury. 
 
IMPORTANT : 
-​
Veillez à renommer vos travaux avec vos nom et prénom. 
Les fichiers ne pourront pas être déposés sur la plateforme après le temps imparti.
 

## Page 2

ANNEXES 
Annexe 1 : Résultats de l’enquête sur le niveau de compétences des collaborateurs 
●​
Description de l'enquête et objectifs. 
●​
Résultats par niveau de compétence : Débutant, intermédiaire, Avancé  
●​
Résumé des résultats : Points forts et lacunes par niveau de compétence. 
Annexe 2 : Rapport d’audit de sécurité  
●​
Introduction. 
●​
Contexte. 
●​
Résumé exécutif. 
●​
Failles identifiées. 
Annexe 3 :  Inventaire des applications critiques 
●​
Cartographie des principales applications web et API de l’entreprise : 
○​
Application A : Portail utilisateur. 
○​
Application B : API de gestion des données clients. 
○​
Application C : Outil interne de gestion des projets. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

## Page 3

Annexe 1 : Résultats de l’enquête sur le niveau de compétences des collaborateurs 
Dans le cadre de la sécurisation des applications chez SecureDev, une enquête interne a été réalisée 
pour évaluer le niveau de compétences des collaborateurs en matière de sécurité informatique et de 
développement sécurisé. Les résultats permettent de cibler les besoins en formation et de mettre en 
place des actions adaptées pour renforcer les capacités techniques en sécurité des applications. 
Résultats par niveau de compétence 
L'enquête a permis de regrouper les collaborateurs en fonction de trois niveaux de compétence : 
Débutant, Intermédiaire, et Avancé. Ces niveaux sont définis en fonction de leur maîtrise des bonnes 
pratiques de sécurité, des méthodologies de développement sécurisé, et des outils de test de 
sécurité. 
 
Compétence 
 
 
Description 
 
Nombre de 
collaborateurs 
 
Recommandations de formation 
 
Débutant 
 
 
 
Connaissances de base en 
sécurité ; peu de familiarité 
avec les pratiques de Security 
by Design ou les outils de 
sécurité. 
 
 
15 
 
À définir 
 
Intermédiaire 
 
 
Maîtrise des concepts de 
sécurité applicative, 
connaissances de base des 
outils de test (ex. : 
SonarQube). 
25 
 
 
À définir 
 
Avancé 
 
 
Connaissance approfondie des 
standards de sécurité et 
expérience dans la mise en 
œuvre de politiques de 
sécurité. 
10 
 
 
À définir 
 
 
Résumé des résultats 
Les résultats montrent une majorité de collaborateurs ayant un niveau intermédiaire, avec des 
lacunes identifiées dans les pratiques de sécurité avancée et l'automatisation des tests. Un 
programme de formation et de mise à niveau est recommandé pour homogénéiser les compétences 
de base et offrir des opportunités de spécialisation pour les collaborateurs avancés. 
 

## Page 4

 
Annexe 2 : Rapport d’Audit de Sécurité – SecureDev 
1. Introduction 
 
●​
Client : SecureDev 
●​
Objectif : L’audit vise à évaluer la sécurité des processus et des applications développés par 
SecureDev, en identifiant les failles potentielles et en proposant des recommandations 
adaptées. 
2. Contexte 
SecureDev est une entreprise spécialisée dans le développement d’applications web et mobiles. Cet 
audit a été commandité suite à la détection de plusieurs failles de sécurité, dans le but de renforcer la 
sécurité des applications et de répondre aux normes de sécurité actuelles. 
 
3. Résumé exécutif 
Le rapport présente une analyse approfondie des vulnérabilités identifiées dans le système, classées 
par criticité (critique, élevé, moyen, faible). 
 
4. Failles identifiées 
1.​ Absence de Multi-Factor Authentication (MFA) pour les administrateurs 
○​
Criticité : Élevée 
○​
Description : Aucun mécanisme de vérification en plusieurs étapes pour les 
utilisateurs administrateurs, ce qui expose les comptes sensibles au risque de 
compromission. 
○​
Impact : Risque d’accès non autorisé à des données sensibles en cas de vol de mot 
de passe. 
2.​ Injections SQL sur plusieurs API exposées 
○​
Criticité : Critique 
○​
Description : Des vulnérabilités aux injections SQL permettent à des attaquants de 
manipuler les bases de données. 
○​
Impact : Compromission de la base de données, perte et modification de données. 
3.​ Faiblesses dans la gestion des droits d’accès pour les utilisateurs finaux 
○​
Criticité : Moyenne 
○​
Description : Accès étendu aux utilisateurs finaux, permettant un accès non 
nécessaire à des données. 
○​
Impact : Accès non autorisé à des informations sensibles. 
4.​ Absence de tests de sécurité automatisés dans le cycle de développement 
○​
Criticité : Moyenne 
○​
Description : Aucun processus de tests automatisés pour détecter les vulnérabilités. 
○​
Impact : Failles non détectées avant la mise en production. 
 

## Page 5

L’audit met en évidence plusieurs failles critiques nécessitant une attention immédiate. La mise en 
œuvre des recommandations proposées renforcera la sécurité de SecureDev en minimisant les 
risques associés aux failles actuelles et en instaurant des pratiques sécurisées à long terme.  
Cette annexe vous permettra de diagnostiquer les failles et d'analyser les vulnérabilités du système 
de sécurité SecureDev. 
 
 
 

## Page 6

 
Annexe 3 : Inventaire des applications critiques  
Application 
Description 
Vulnérabilités identifiées 
 
Application A 
Portail permettant aux 
utilisateurs de gérer leurs 
informations  
Absence MFA 
Absence de validation des 
entrées (risque injection SQL) 
 
Application B 
API de gestion de données 
exposées aux clients externes 
 
Manque de contrôle d’accès 
 
Application C  
Outil de gestion de projets  
Manque de tests de sécurité 
automatique 
 
Flux des Interactions 
●​
Application A ↔ API (B) : Accès aux données client. Requiert des contrôles d'accès et de 
validation des entrées pour prévenir les risques. 
●​
Application C ↔ API (B) : Accès sécurisé aux données de projet avec surveillance continue 
pour les vulnérabilités. 
Ce tableau présente les liens entre les applications, les vulnérabilités critiques, et les contrôles de 
sécurité recommandés pour chaque élément. Il vous permettra de proposer un plan d’actions et de 
suivi. 
 
