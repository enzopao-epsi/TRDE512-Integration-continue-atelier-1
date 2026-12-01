---
name: moderer-contribution
description: Relire une pull request de fiche CheatOps, l'évaluer avec la grille, puis rédiger la décision sous forme de commande GitOps (/approve, /hold, /risque, /reject) et de réponse type. À utiliser par ou pour un mainteneur qui modère la file de PR.
---

# Modérer une contribution

## Quand utiliser ce skill

- Un mainteneur demande de relire une ou plusieurs PR ouvertes.
- La file de PR est longue et il faut la trier par priorité.

## Documents joints

- [`grille-evaluation.md`](grille-evaluation.md) : critères et barème de la relecture.
- [`modeles-reponses.md`](modeles-reponses.md) : réponses types à adapter.
- Liste des commandes GitOps : README, section « Commandes GitOps ».

## Règle d'or

L'assistant **propose** une décision et un commentaire ; c'est le mainteneur qui publie `/approve`.
Ne jamais fusionner une fiche `destructif` sans relecture humaine explicite.

## Procédure

### 1. Trier la file (si plusieurs PR)

Traiter dans cet ordre, qui reprend la priorité des options de modération du README :

1. PR qui touchent `scripts/`, `schema/` ou `.github/` (impact sur la sécurité de toute la chaîne) ;
2. PR avec le label `risque:destructif` ou dont la commande correspond à un motif dangereux ;
3. PR avec contrôles **verts**, label `premiere-contribution` en premier (accueil rapide) ;
4. PR avec contrôles rouges depuis plus de 7 jours (relancer ou fermer).

### 2. Lire les contrôles automatiques

- Contrôle **Valider les fiches** rouge : ne pas relire le fond. Expliquer l'erreur avec la réponse
  type « Contrôle automatique en échec » et poser `/label a-completer`.
- Contrôle vert : passer à la relecture de fond.

### 3. Relire le fond avec la grille

Appliquer [`grille-evaluation.md`](grille-evaluation.md) : exactitude, risque, explication, exemple,
données sensibles, doublon sémantique, périmètre. Noter chaque critère et calculer le total.

Points d'attention :

- **Exactitude** : l'option existe-t-elle dans la version courante de l'outil ? (`man`, `Get-Help`,
  documentation Cisco/Docker/PostgreSQL.) En cas de doute, demander une source.
- **Risque sous-estimé** : une commande qui redémarre, supprime, écrase ou coupe un lien n'est jamais `aucun`.
  Proposer `/risque prudence` ou `/risque destructif` et demander l'avertissement correspondant.
- **Doublon sémantique** : la CI ne détecte que les doublons exacts. Chercher les fiches au titre proche.
- **Données sensibles** : IP publique, nom de domaine réel, utilisateur nominatif, jeton.

### 4. Décider

| Situation | Commandes GitOps | Réponse type |
|---|---|---|
| Première contribution | `/welcome` (en plus de la décision) | Accueil |
| Total ≥ 16/20, aucun critère éliminatoire | `/approve` | Approbation |
| Corrections mineures | `/label a-completer` | Demande de modification |
| Risque sous-estimé | `/risque destructif` puis `/hold` | Risque sous-estimé |
| Doublon | `/reject doublon` | (automatique) + lien vers la fiche existante |
| Commande dangereuse sans avertissement, auteur injoignable | `/reject dangereux` | (automatique) |
| Hors périmètre (autre outil, article, publicité) | `/reject hors-sujet` | (automatique) |
| Fiche destructive correcte | `/approve` par **deux** mainteneurs différents | Approbation |

### 5. Rédiger le commentaire

- Partir du modèle de [`modeles-reponses.md`](modeles-reponses.md), remplacer les `{variables}`.
- Toujours remercier, toujours dire **quoi** changer et **pourquoi**, avec une suggestion GitHub
  (bloc ```suggestion) quand c'est une ligne.
- Mettre la commande GitOps **seule sur la première ligne** d'un commentaire séparé : le workflow
  ne lit que le début du commentaire.

### 6. Rendre compte au mainteneur

Pour chaque PR relue, résumer en une ligne : numéro, fiche, score, décision proposée, commentaire prêt à publier.

## Ce que le skill ne doit pas faire

- Publier `/approve` sans validation humaine.
- Modifier la branche du contributeur sans son accord (proposer des suggestions à la place).
- Être sec ou ironique : la plupart des contributeurs sont bénévoles et débutants.
