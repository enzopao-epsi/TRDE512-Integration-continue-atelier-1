# Apparence du site

Ce dossier est copié tel quel dans `build/docs/assets/` par `scripts/generer_site.py`,
puis utilisé par `mkdocs.yml`.

| Fichier | Rôle |
|---|---|
| `images/logo.svg` | Logo et favicon (invite `>_` ambre sur fond encre) |
| `stylesheets/cheatops.css` | Couleurs CheatOps (clair et sombre), accueil, cartes des fiches, badges de risque, formulaire |
| `javascripts/proposer.js` | Formulaire « Proposer une commande » : génère la fiche YAML et ouvre GitHub |

Pour changer une couleur, modifier les variables `--cheatops-*` en haut de `cheatops.css`.
