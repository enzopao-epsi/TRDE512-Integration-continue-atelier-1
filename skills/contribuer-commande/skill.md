---
name: contribuer-commande
description: Rédiger une fiche de commande CheatOps (Linux, PowerShell, Cisco IOS, Docker, PostgreSQL) au format YAML, la valider et ouvrir la pull request. À utiliser quand on veut ajouter ou corriger une fiche, ou convertir une issue « Proposer une commande » en PR.
---

# Contribuer une fiche de commande

## Quand utiliser ce skill

- L'utilisateur veut ajouter une commande à CheatOps.
- L'utilisateur veut corriger ou améliorer une fiche existante.
- Un mainteneur demande de transformer une issue étiquetée `proposition` en pull request.

## Documents joints

- [`modele-fiche.yaml`](modele-fiche.yaml) : modèle commenté à copier.
- [`checklist-fiche.md`](checklist-fiche.md) : contrôles à faire avant d'ouvrir la PR.
- Schéma de référence : `schema/commande.schema.json`.
- Motifs dangereux : `scripts/commandes_dangereuses.yaml`.

## Procédure

### 1. Rassembler les informations

Il faut obtenir : l'outil, la commande exacte, ce qu'elle fait, un exemple réel, le niveau de risque.
Si l'une manque, la demander à l'utilisateur plutôt que l'inventer.
Pour une issue `proposition`, lire les champs du formulaire et noter le pseudo GitHub de l'auteur de l'issue.

### 2. Vérifier que la fiche n'existe pas déjà

```bash
grep -ril "<mot-clé de la commande>" commandes/<outil>/
```

Si une fiche proche existe, proposer d'**améliorer** cette fiche plutôt que d'en créer une nouvelle.

### 3. Choisir l'identifiant

- Format : `<outil>-<nom-court-en-kebab-case>`, par exemple `linux-ss-ports-ecoute`.
- Le fichier s'appelle `<id>.yaml` et se range dans `commandes/<outil>/`.

### 4. Rédiger la fiche

Partir de `modele-fiche.yaml` et respecter ces règles :

- `titre` : verbe à l'infinitif, 10 à 90 caractères (« Lister les ports en écoute… »).
- `commande` : une seule ligne ; paramètres à remplacer entre chevrons (`<service>`, `<hote>`).
- `explication` : expliquer **chaque option** utilisée, et dire ce que la commande remplace le cas échéant.
- `exemple` : réel, avec l'invite (`$`, `PS>`, `R1#`) et un extrait de sortie. **Anonymiser** :
  IP privées (`192.168.x.x`, `10.x.x.x`), noms génériques (`srv-web01`), jamais de mot de passe ni de jeton.
- `risque` :
  - `aucun` : lecture seule ;
  - `prudence` : modifie l'état mais c'est réversible (redémarrage de service, changement de config) ;
  - `destructif` : perte de données, coupure réseau ou action irréversible.
- `avertissement` : obligatoire si le risque n'est pas `aucun`. Il dit **ce qui peut mal tourner** et
  **comment vérifier avant** d'exécuter.
- `auteur` : pseudo GitHub de la personne qui propose la commande (pas celui de l'IA).

En cas de doute sur le risque, choisir le niveau **supérieur**.

### 5. Valider en local

```bash
pip install -r requirements.txt
python scripts/valider.py commandes/<outil>/<id>.yaml
python scripts/generer_site.py && mkdocs build --strict
```

Corriger toutes les erreurs signalées. Ne jamais modifier `scripts/commandes_dangereuses.yaml` pour
faire passer une fiche : renseigner `risque: destructif` et un `avertissement` à la place.

### 6. Commiter et ouvrir la PR

```bash
git switch -c fiche/<id>
git add commandes/<outil>/<id>.yaml
git commit -m "feat(<outil>): ajouter la fiche <nom-court>"
git push -u origin fiche/<id>
```

- Une PR = une fiche.
- Remplir le modèle de PR et cocher la checklist ([`checklist-fiche.md`](checklist-fiche.md)).
- Si la PR vient d'une issue : ajouter `Closes #<numéro>` et « Proposée par @<auteur> » dans la description.

### 7. Après l'ouverture

Surveiller le contrôle **Valider les fiches**. S'il est rouge, lire les annotations, corriger,
puis pousser un nouveau commit sur la même branche (ne pas ouvrir une nouvelle PR).

## Ce que le skill ne doit pas faire

- Inventer une option ou une sortie de commande qu'il n'a pas pu vérifier.
- Utiliser les commandes GitOps de modération (`/approve`…) : elles sont réservées aux mainteneurs.
- Regrouper plusieurs fiches dans une même PR.
