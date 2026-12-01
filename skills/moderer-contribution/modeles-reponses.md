# Réponses types de modération

Remplacer les `{variables}`. Ton : vouvoiement, chaleureux, précis.
Les réponses de `/reject` sont publiées automatiquement par le workflow `commandes-gitops.yml`
(garder les deux textes synchronisés).

---

## Accueil (première contribution)

> Bienvenue @{auteur} et merci pour cette première contribution à CheatOps ! 🎉
> Un mainteneur relit votre fiche dans les prochains jours. Les contrôles automatiques s'affichent en
> bas de la PR : s'ils sont rouges, il suffit de pousser un nouveau commit sur la même branche.

## Approbation

> Merci @{auteur}, la fiche **{titre}** est claire et vérifiée. ✅
> Elle sera en ligne sur le site quelques minutes après la fusion.

Puis, dans un commentaire séparé :

```
/approve
```

## Contrôle automatique en échec

> Merci @{auteur} ! Le contrôle **Valider les fiches** signale :
>
> {erreur copiée depuis les annotations}
>
> Pour vérifier en local avant de pousser : `python scripts/valider.py commandes/{outil}/{id}.yaml`.
> Le modèle commenté est dans `skills/contribuer-commande/modele-fiche.yaml`.

## Demande de modification

> Merci @{auteur}, la fiche est presque prête. Quelques points avant fusion :
>
> - {point 1 : quoi changer et pourquoi}
> - {point 2}
>
> J'ai ajouté des suggestions directement sur les lignes concernées : le bouton « Commit suggestion » suffit.

## Risque sous-estimé

> Merci @{auteur} ! Cette commande {effet : supprime / écrase / redémarre / coupe} {cible}, elle doit
> donc être marquée `risque: destructif` avec un avertissement qui explique comment vérifier avant
> de l'exécuter, par exemple :
>
> ```yaml
> risque: destructif
> avertissement: >
>   {proposition d'avertissement}
> ```
>
> La PR est en attente (`/hold`) le temps de cette correction.

## Doublon

> Merci @{auteur} ! Cette commande est déjà couverte par la fiche
> [{id_existant}](../blob/main/commandes/{outil}/{id_existant}.yaml).
> Si votre version apporte quelque chose (option, exemple, cas d'usage), le plus utile est de
> l'ajouter à cette fiche : une PR de modification est la bienvenue !

## Donnée sensible détectée

> @{auteur}, l'exemple contient ce qui ressemble à {type : un mot de passe / un jeton / une IP publique}.
> Merci de le remplacer par une valeur fictive. **S'il s'agit d'un vrai secret, révoquez-le dès maintenant** :
> même après correction, il reste visible dans l'historique de la PR.

## Hors périmètre

> Merci @{auteur} pour cette proposition. CheatOps se limite pour l'instant à Linux, PowerShell,
> Cisco IOS, Docker et PostgreSQL. Si vous pensez qu'un nouvel outil mérite sa place,
> ouvrez une discussion : c'est ainsi que le périmètre évoluera.

## Relance d'une PR inactive (14 jours)

> Bonjour @{auteur}, cette PR attend des corrections depuis deux semaines. Avez-vous besoin d'aide ?
> Sans nouvelle d'ici 7 jours, nous la fermerons. Vous pourrez la rouvrir à tout moment.
