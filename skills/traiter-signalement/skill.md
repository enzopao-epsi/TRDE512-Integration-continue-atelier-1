---
name: traiter-signalement
description: Trier une issue « Signaler une erreur » sur une fiche CheatOps publiée, vérifier le problème, puis proposer la correction en PR ou fermer l'issue avec une réponse type. À utiliser par ou pour un mainteneur.
---

# Traiter un signalement d'erreur

La modération continue après la publication : chaque fiche du site a un lien **Signaler une erreur**
qui ouvre une issue avec le label `erreur-fiche` (option 13 de la section Modération du README).

## Documents joints

- [`modeles-reponses.md`](modeles-reponses.md) : réponses types pour l'issue.

## Procédure

### 1. Qualifier

Lire l'issue : identifiant de la fiche, type de problème, détails.
Ouvrir `commandes/<outil>/<id>.yaml`. Si la fiche n'existe pas, demander l'identifiant exact
(réponse « Fiche introuvable »).

### 2. Prioriser

| Type | Priorité | Délai visé |
|---|---|---|
| Danger non signalé | 🔴 critique | Le jour même : passer d'abord la fiche en `risque: destructif` avec un avertissement, discuter ensuite |
| Commande incorrecte | 🟠 haute | 3 jours |
| Explication fausse | 🟠 haute | 3 jours |
| Commande obsolète | 🟡 normale | 2 semaines |
| Autre | 🟢 basse | Selon disponibilité |

Ajouter le label de priorité (`priorite:critique`, `priorite:haute`…).

### 3. Vérifier

Consulter la documentation officielle de l'outil, la version concernée, et si possible tester la commande.
Ne jamais conclure « l'utilisateur a tort » sans source.

### 4. Agir

- **Signalement fondé** : créer la branche `correction/<id>`, corriger la fiche en suivant le skill
  [`contribuer-commande`](../contribuer-commande/skill.md), commit `fix(<outil>): corriger la fiche <id>`,
  PR avec `Closes #<numéro>` et remerciement du signaleur. Réponse type « Signalement fondé ».
- **Commande obsolète mais encore utilisée** (`ifconfig`, `netstat`) : ne pas supprimer ; ajouter dans
  l'explication la commande moderne à préférer.
- **Signalement non fondé** : répondre avec la source qui confirme la fiche, puis fermer
  (réponse type « Signalement non confirmé »).

### 5. Suivre

Si une même fiche reçoit trois signalements, proposer en plus une relecture complète de la fiche
par un mainteneur spécialiste de l'outil (CODEOWNERS).
