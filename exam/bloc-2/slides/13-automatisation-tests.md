---
type: content
section: Partie 3 · DevSecOps
footer: Sécurité dans le pipeline — bloquante sur Critique / Haute.
---

# Automatisation des tests de sécurité  ·  C7

- Étape 1 — Local (pre-commit) : Gitleaks · linters sécu
- Étape 2 — Pull Request : check-list sécu + SAST (Semgrep / SonarQube) + SCA (audit deps)
- Étape 3 — Build : scan des images (Trivy) · SBOM
- Étape 4 — Préprod : DAST (OWASP ZAP) avant MEP des apps A/B
- Étape 5 — Go / No-Go : 0 faille Critique/Haute non traitée pour MEP
- Étape 6 — Production : surveillance continue de l'API B (logs, alertes) · revue des accès

## Notes oral

- Slide de synthèse : annoncer les 6 étapes en 30 s, chacune est détaillée slides 14 à 19.
- Répond directement au point 4 du sujet (« à chaque étape d'un projet ») + faille « pas de tests auto ».
- SonarQube est déjà connu des intermédiaires (enquête) → point d'appui.
- Distinguer SAST (code) / SCA (deps) / DAST (app qui tourne).
- Bloquant = sinon la formation reste théorique et les failles repassent en prod.
