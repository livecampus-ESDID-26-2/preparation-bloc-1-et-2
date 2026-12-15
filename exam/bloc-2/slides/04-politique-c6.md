---
type: content
section: Partie 2 · Politique
footer: Objectifs proportionnés à A/B/C, sponsorisés par la direction.
---

# Objectifs de sécurité & politique  ·  C6

- Objectifs : Confidentialité données clients · Intégrité API · Disponibilité livraisons
- Acteurs : Direction · RSSI · CTO · Lead Devs · PO · RH
- Règles : Security by Design sur A/B · MFA admin obligatoire · moindre privilège
- Délais de correction : critique 2 jours · élevée 1 semaine · moyenne 1 mois · faible 3 mois
- Exceptions : 1 mois maximum, avec une protection temporaire
- Suivi : politique revue et améliorée chaque année

## Notes oral

- C6 = formaliser les objectifs SecureDev, pas un PDF générique.
- Rôles des acteurs :
  - Direction : valide la politique, donne le budget et le temps de formation ;
  - RSSI : écrit et fait appliquer la politique, signe les exceptions, suit les indicateurs ;
  - CTO : choisit les outils et fait intégrer les contrôles dans le pipeline ;
  - Lead Devs : appliquent le référentiel dans leur équipe, font les revues de code, décident du Go / No-Go avec les Champions ;
  - PO : ajoute les exigences de sécurité dans les user stories et priorise les corrections dans le backlog ;
  - RH : organisent les formations et l'onboarding, avec le référent handicap.
- S'appuyer sur les procédures existantes : processus de développement et de MEP, SonarQube déjà connu des intermédiaires, rapport d'audit.
- Citer MFA et SQLi comme déclencheurs de la politique (issus de l'audit).
- Délais de correction = les SLA : 48 h pour la SQLi (critique), 7 jours pour le MFA (élevé), 30 jours pour les droits (moyen) ; faible = 3 mois, avec la version suivante. L'audit classe sur ces 4 niveaux.
- Exception = dérogation signée par le RSSI, limitée dans le temps, avec une mesure compensatoire (ex. WAF en attendant le correctif).
- Revue annuelle = cycle PDCA ; la maturité se mesure avec OWASP SAMM. Ces termes sont à dire si le jury creuse.
