# Trame de soutenance orale — BC01 & BC02

> **Posture devant le jury (1 responsable pédagogique + 2 professionnels externes) :** tu es un **consultant / expert sécurité** qui présente ses conclusions à un **comité de direction (COMEX) + DSI/CTO**.  
> **Règle slides :** 1 message clé par slide, 3–5 points courts, des tableaux visuels, **zéro pavé de texte**.

---

## 1. Plan de soutenance BC01 — Audit, EBIOS RM & Préparation CSPN (10–12 slides)

| # | Titre de la slide | Contenu visuel | Compétence |
|---|---|---|---|
| **1** | Page de titre | Nom du client, produit cible (TOE), objectif CSPN, ton nom | Intro |
| **2** | Contexte & Cadrage | Enjeu métier + **nuance clé** : CSPN = produit (TOE) vs ISO 27001 = organisation | C1 / C5 |
| **3** | Plan d'audit & Cadre légal | Périmètre inclus/exclu, boîte grise/blanche, outils (Nessus/Burp/SAST/Trivy), planning, art. 323-1 & RGPD | **C1** |
| **4** | EBIOS RM — Enjeux & Socle (At. 1) | Tableau Valeurs Métier / Biens Supports / ER (Gravité 1–4) + scores socle ANSSI (0–3) | **C2** |
| **5** | EBIOS RM — Menaces & Scénarios (At. 2–4) | SR/OV retenus + schéma du scénario prioritaire (*Entrée → Chemin → Impact* / EE.1–EE.4) + Vraisemblance | **C2** |
| **6** | Synthèse d'audit & Points forts | Répartition des vulnérabilités par criticité + **2–3 points positifs** | **C3** |
| **7** | Zoom sur 2 vulnérabilités critiques | Fiche synthétique : PoC, impact DICT, **cause racine** (pas juste le symptôme) | **C2 / C3** |
| **8** | Analyse des écarts aux référentiels | Tableau de conformité (ANSSI, OWASP ASVS, ISO 27002, CSPN) | **C3** |
| **9** | Plan d'action priorisé (Atelier 5) | Matrice 2×2 (Tech/Org × Corr/Prév) + interactions SI + jalons P1→P4 + KPI + risque résiduel | **C4** |
| **10** | Feuille de route CSPN & Cible de sécurité | Ébauche Cible de sécurité (TOE, biens, menaces, fonctions) + frise chronologique jusqu'au CESTI | **C5** |
| **11** | Conclusion & Ouverture BC02 | Synthèse décisionnelle + ouverture : « corriger ne suffit pas, il faut ancrer par une politique & la formation » | Transversal |

---

## 2. Plan de soutenance BC02 — Politique, Référentiel, Veille & Formation (10–12 slides)

| # | Titre de la slide | Contenu visuel | Compétence |
|---|---|---|---|
| **1** | Page de titre | Entreprise, objectif « Sécuriser les développements & former au Security by Design », ton nom | Intro |
| **2** | Diagnostic des 3 données d'entrée | Synthèse visuelle : Cartographie (N1/N2/N3) + Failles d'audit + Résultats enquête (dont écarts déclaratif/réel) | C6 / C9 |
| **3** | Politique de Sécurité Applicative | Acteurs co-constructeurs, règles clés par criticité, SLA vulnérabilités, dérogations, PDCA / OWASP SAMM | **C6** |
| **4** | Référentiel « Développeur Sécurité » | Principes *Security by Design*, règles par stack réelle + 1 exemple visuel ❌/✅ | **C7** |
| **5** | Protocoles de tests & CI/CD | Frise S-SDLC : pre-commit (Gitleaks) → PR (check-list + SAST/SCA) → Préprod (DAST) → Prod | **C7** |
| **6** | Dispositif de veille (3 axes) | Tableau filtré par cartographie/SBOM : Technique (CERT-FR/KEV), Juridique (RGPD/NIS2/CRA), **Opportunités tech** | **C8** |
| **7** | Analyse des compétences | Matrice de compétences (0–3), biais déclaratif vs audit, **groupes de niveau G1→G5**, futurs *Security Champions* | **C9** |
| **8** | Plan de formation & Ateliers | Programme des modules (*Attack & Fix*, STRIDE, *Secure Code Review*, DevSecOps), planning trimestriel | **C10** |
| **9** | Pérennisation & Mesure (Kirkpatrick) | Réseau *Security Champions* (temps dédié), *Lunch & Learn*, onboarding + KPI sur les 4 niveaux Kirkpatrick | **C10** |
| **10** | Accessibilité & Handicap (RGAA 4.1) | 4 principes POUR appliqués concrètement aux supports, vidéos, quiz et labs + lien référent handicap | **C11** |
| **11** | Conclusion & Prochaines étapes | Synthèse ROI sécurité (baisse des vulnérabilités, culture *Shift Left*, conformité durable) | Transversal |

---

## 3. Phrases de transition pro (posture consultant)

- **Démarrage BC01 :** *« Avant de lancer le moindre outil, nous avons cadré le périmètre et levé une ambiguïté importante : la CSPN certifie le produit X, et non l'organisation entière. »*
- **Transition Audit → Plan d'action :** *« Corriger cette injection SQL répare le symptôme ; notre plan d'action traite aussi la cause racine pour qu'elle ne réapparaisse pas au prochain sprint. »*
- **Transition Enquête → Formation (BC02) :** *« L'enquête montre que 40 % des développeurs pensaient maîtriser les injections, alors que l'audit en a relevé une en production : nous avons donc choisi des ateliers pratiques Attack & Fix plutôt que des cours descendants. »*
- **Transition RGAA (BC02) :** *« L'accessibilité RGAA n'est pas une option réglementaire : en évitant le code en capture d'écran et en doublant les codes couleur par du texte, on rend la formation accessible aux personnes en situation de handicap et plus claire pour toute l'équipe. »*
