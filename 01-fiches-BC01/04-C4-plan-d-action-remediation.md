# Fiche C4 — Établir un plan d'action correctif et préventif

> **Compétence officielle (RNCP37173BC01) :** *« Établir un plan d'action comportant les mesures de sécurité techniques et organisationnelles correctives et préventives, afin de corriger les non conformités et remédier aux failles de sécurité des applications et de leurs interactions avec le système d'information. »*
>
> **Sources de cours :** `12-cours-de-reference/01-methodologie-audit.md` (Ch. 3) (§ D, E, F), `chapitre-4` (§ B), `12-cours-de-reference/03-strategie-si-normes-pca-pra.md` (Ch. 7) (§ D), `12-cours-de-reference/04-remediation-et-legislation.md` (Ch. 6) & `7`, `09-banque-references.md` (Matrice SLA).

---

## 1. Qualités d'une bonne recommandation (`Méthodologie-Audit ch.3 § D–E`)

Une recommandation n'est pas un vœu pieux théorique. Elle doit être :
- **Claire et compréhensible** par l'équipe qui va la mettre en œuvre ;
- **Directement liée à un constat** (traçabilité `VULN-XX` / `EC-XX` → `ACT-XX`) ;
- **Priorisée** selon le niveau de risque ;
- **Réaliste et proportionnée** aux contraintes (budget, disponibilité, legacy) ;
- **Planifiée dans le temps** avec un responsable et un critère de validation.

---

## 2. Les 4 cases obligatoires du plan d'action

L'énoncé de C4 exige explicitement **deux axes croisés** : **Technique vs Organisationnel** et **Correctif vs Préventif**.

| | **Mesures correctives** *(réparer l'existant)* | **Mesures préventives** *(éviter que ça revienne)* |
|---|---|---|
| **Techniques** | • Corriger les vulnérabilités applicatives (requêtes préparées, encodage XSS, contrôle d'accès)<br>• Mettre à jour / patcher les composants et images Docker vulnérables<br>• Durcir les configurations (TLS, en-têtes HTTP, désactivation de services inutiles)<br>• Rotation des secrets et invalidation des sessions | • Intégrer **SAST / SCA / DAST** dans la CI/CD avec seuils bloquants<br>• Déployer **MFA**, bastion d'administration, gestionnaire de secrets<br>• **Segmentation réseau** (principe de défense en profondeur, cloisonnement DMZ / applicatif / BDD)<br>• Journalisation centralisée et supervision (SIEM / monitoring) |
| **Organisationnelles** | • Revue immédiate des droits et révocation des comptes orphelins/privilégiés excessifs<br>• Formaliser la procédure de gestion de crise / réponse à incident<br>• Notification réglementaire si violation avérée (CNIL 72 h) | • Mettre en place une **PSSI** et un **référentiel développeur sécurité** *(lien BC02)*<br>• Instaurer la **revue de code obligatoire** par les pairs<br>• Mettre en place un **plan de formation** et une **veille vulnérabilités** *(lien BC02)*<br>• Planifier des audits et tests de reprise (PCA/PRA) réguliers |

---

## 3. Prendre en compte les interactions avec le SI

L'énoncé précise : *« des applications **et de leurs interactions avec le système d'information** »*. Penser systématiquement à :
- **Authentification / annuaire** : SSO, LDAP, Active Directory, OAuth2/OIDC (compromettre un compte applicatif ne doit pas ouvrir le SI) ;
- **Bases de données** : compte applicatif au **moindre privilège** (jamais `root`/`sa`), chiffrement des flux ;
- **API et tiers** (`Stratégie-SI ch.5`) : authentification des API, validation des payloads entrants, cloisonnement des flux ETL / partenaires ;
- **Réseau et hébergement** : WAF, pare-feu, cloisonnement environnement prod / préprod / dev, sauvegardes déconnectées (règle 3-2-1).

---

## 4. Priorisation et séquencement dans le temps

On s'appuie sur la **matrice de risque** (Gravité × Vraisemblance, ou CVSS × Exposition × Exploitabilité) :

| Horizon | Priorité | Type d'actions | Exemples |
|---|---|---|---|
| **Immédiat (0–15 jours)** | **P1 — Critique / Quick wins** | Mesures à fort impact et mise en œuvre rapide | Patch critique exposé Internet, correction SQLi, révocation comptes admin inutiles, activation MFA admin |
| **Court terme (1–3 mois)** | **P2 — Élevée** | Corrections structurantes et socle d'hygiène ANSSI | Durcissement configurations, centralisation des logs, montée de versions, SAST/SCA en CI |
| **Moyen terme (3–6 mois)** | **P3 — Modérée** | Architecture, gouvernance et prévention | Refonte segmentation réseau, PSSI applicative, référentiel développeur, plan de formation |
| **Long terme (6–12 mois)** | **P4 — Amélioration continue** | Maturité et certification | Audit à blanc, passage **CSPN / ISO 27001**, exercices de crise, revues périodiques |

---

## 5. Modèle de tableau de plan d'action (prêt pour le cas pratique)

| ID | Lien constat | Action | Nature | Priorité / Délai | Responsable | Indicateur de vérification (KPI) |
|---|---|---|---|---|---|---|
| ACT-01 | VULN-01 | Passer en requêtes préparées PDO sur `/api/login` | Tech. / Corr. | P1 — J+7 | Lead Dev | Contre-audit Burp négatif + test unitaire SQLi vert |
| ACT-02 | VULN-02 | Activer MFA sur tous les accès admin | Tech. / Prév. | P1 — J+15 | Admin Sys / RSSI | 100 % des comptes admin avec MFA actif |
| ACT-03 | EC-02 | Ajouter Semgrep + Trivy en étape bloquante CI | Tech. / Prév. | P2 — M+1 | DevSecOps | 0 vulnérabilité critique/haute mergée sur `main` |
| ACT-04 | EC-05 | Former les devs à l'OWASP Top 10 | Org. / Prév. | P3 — M+3 | RSSI / RH | > 90 % des devs formés, baisse des alertes SAST |

---

## 6. Boucle de suivi (`Stratégie-SI ch.7 § D`)

Un plan d'action n'est fini que lorsqu'il est **vérifié** :
1. **Identification** (audit, revue de code, tests) ;
2. **Analyse et hiérarchisation** ;
3. **Mise en œuvre des actions correctives** ;
4. **Contre-audit / tests de validation** (prouver que la faille est bien fermée sans régression) + **mesure du risque résiduel** (Atelier 5 EBIOS RM).
