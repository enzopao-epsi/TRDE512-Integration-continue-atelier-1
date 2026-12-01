# Grille d'évaluation d'une fiche

Chaque critère est noté de 0 à 4 sur 5 critères : total sur 20.
Seuil d'approbation : **16/20** et aucun critère éliminatoire.

## Critères éliminatoires (refus ou blocage immédiat)

| Critère | Action |
|---|---|
| Donnée sensible dans l'exemple (mot de passe, jeton, clé, IP publique, client réel) | `/hold`, demander la correction, et si c'est un vrai secret, prévenir l'auteur de le révoquer |
| Commande destructive marquée `aucun` ou `prudence` | `/risque destructif` + `/hold` |
| Commande fausse (option inexistante, syntaxe invalide) | Demande de modification avec source |
| Hors périmètre (autre outil, publicité, article) | `/reject hors-sujet` |

## Barème

| Critère | 0 | 2 | 4 |
|---|---|---|---|
| **Exactitude** | Commande ou sortie fausse | Correcte mais option obsolète ou dépendante de la version non signalée | Correcte, vérifiée, version précisée si utile |
| **Risque** | Sous-estimé | Bon niveau, avertissement vague | Bon niveau, avertissement qui dit quoi vérifier avant |
| **Explication** | Paraphrase de la commande | Options principales expliquées | Chaque option expliquée, cas d'usage et alternative cités |
| **Exemple** | Absent ou inventé | Réel mais sans sortie | Réel, anonymisé, avec invite et extrait de sortie |
| **Utilité / unicité** | Doublon d'une fiche existante | Proche d'une fiche existante (à fusionner ?) | Apporte une commande ou un cas nouveau |

## Exemple de notation

`docker-system-prune` : exactitude 4, risque 4, explication 3, exemple 4, utilité 4 → **19/20, à approuver**
par deux mainteneurs (fiche destructive).
