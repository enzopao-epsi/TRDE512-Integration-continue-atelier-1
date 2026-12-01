# Checklist avant d'ouvrir la PR

À recopier (cochée) dans la description de la PR.

## Contenu

- [ ] La commande a été testée (ou vient de la documentation officielle, citée dans `sources`).
- [ ] Chaque option de la commande est expliquée dans `explication`.
- [ ] L'exemple est réel, avec invite (`$`, `PS>`, `R1#`) et extrait de sortie.
- [ ] Aucune donnée sensible : pas de mot de passe, jeton, IP publique, nom de client ou de domaine réel.

## Risque

- [ ] `risque` est renseigné ; en cas de doute, le niveau supérieur a été choisi.
- [ ] Si `prudence` ou `destructif` : `avertissement` dit ce qui peut mal tourner et comment vérifier avant.

## Forme

- [ ] Fichier `commandes/<outil>/<id>.yaml`, `id` identique au nom du fichier.
- [ ] `python scripts/valider.py <fichier>` ne signale aucune erreur.
- [ ] Pas de doublon (recherche faite dans `commandes/<outil>/`).
- [ ] Une seule fiche dans la PR, message de commit `feat(<outil>): ajouter la fiche <nom-court>`.
