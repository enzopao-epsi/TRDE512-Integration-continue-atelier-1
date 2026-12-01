# Skills CheatOps

Compétences destinées à un assistant IA (Claude Code, Copilot, Cursor…) pour qu'il prenne en charge
les tâches de contribution et de modération du dépôt en suivant exactement les procédures du
[README](../README.md#contribuer).

| Skill | Rôle | Qui l'utilise |
|---|---|---|
| [`contribuer-commande`](contribuer-commande/skill.md) | Rédiger une fiche YAML valide et ouvrir la PR (y compris à partir d'une issue « Proposer une commande ») | Contributeur |
| [`moderer-contribution`](moderer-contribution/skill.md) | Relire une PR de fiche, décider, répondre avec une commande GitOps et une réponse type | Mainteneur |
| [`traiter-signalement`](traiter-signalement/skill.md) | Trier une issue « Signaler une erreur » et proposer le correctif | Mainteneur |

Chaque dossier contient un `skill.md` (procédure) et les documents dont l'assistant a besoin
(modèles, grilles, réponses types). Les skills sont versionnés comme le reste : on les améliore par PR.
