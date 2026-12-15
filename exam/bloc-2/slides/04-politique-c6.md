---
type: content
section: Partie 2 · Politique
footer: Objectifs proportionnés à A/B/C, sponsorisés par la direction.
---

# Objectifs de sécurité & politique  ·  C6

- Objectifs : Confidentialité données clients · Intégrité API · Disponibilité livraisons
- Acteurs : Direction · RSSI · CTO · Lead Devs · PO · RH
- Règles : Security by Design sur A/B · MFA admin obligatoire · moindre privilège
- Délais de correction : critique 2 jours · élevée 1 semaine · moyenne 1 mois
- Exceptions : 1 mois maximum, avec une protection temporaire
- Suivi : politique revue et améliorée chaque année

## Notes oral

- C6 = formaliser les objectifs SecureDev, pas un PDF générique.
- S'appuyer sur les procédures existantes : processus de développement et de MEP, SonarQube déjà connu des intermédiaires, rapport d'audit.
- Citer MFA et SQLi comme déclencheurs de la politique (issus de l'audit).
- Délais de correction = les SLA : 48 h pour la SQLi (critique), 7 jours pour le MFA (élevé), 30 jours pour les droits (moyen).
- Exception = dérogation signée par le RSSI, limitée dans le temps, avec une mesure compensatoire (ex. WAF en attendant le correctif).
- Revue annuelle = cycle PDCA ; la maturité se mesure avec OWASP SAMM. Ces termes sont à dire si le jury creuse.
