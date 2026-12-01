# CheatOps

> Les aide-mémoires de commandes des admins système et réseau, écrits par la communauté, relus par la communauté.

CheatOps est un site communautaire francophone destiné aux professionnels de l'infrastructure
(administrateurs système, administrateurs réseau, DevOps, DBA, techniciens support N2/N3).
Il rassemble des **fiches de commandes** courtes et vérifiées pour les outils qu'ils utilisent
tous les jours :

| Outil | Exemples de fiches |
|---|---|
| Linux (bash, coreutils, systemd) | `ss -tulpn`, `journalctl -u`, `find -mtime` |
| PowerShell | `Get-ADUser`, `Test-NetConnection`, `Get-WinEvent` |
| Cisco IOS | `show ip interface brief`, `show running-config`, `switchport mode access` |
| Docker | `docker compose logs -f`, `docker system prune`, `docker exec -it` |
| PostgreSQL | `pg_dump`, `\dt+`, `VACUUM ANALYZE` |

## Concept

### Le problème

Chaque admin garde ses commandes favorites dans un fichier texte, un wiki interne ou sa mémoire.
Les sites d'aide-mémoire existants sont soit trop généralistes, soit en anglais, soit non maintenus,
et rarement relus : une commande destructrice copiée-collée sans avertissement peut coûter cher en production.

### La proposition

- **Une fiche = une commande = un fichier YAML** (outil, commande, explication, exemple, niveau de risque).
- **Le dépôt Git est la seule source de vérité** : toute contribution passe par une *pull request*,
  comme sur [Brown Bag Lunch](https://www.brownbaglunch.fr/).
- **Le site est 100 % statique** : il est régénéré par l'intégration continue à chaque fusion sur `main`
  (MkDocs Material, publié sur GitHub Pages). Aucun serveur, aucune base de données, aucun compte à créer
  en dehors de GitHub.
- **Les contributions sont pré-contrôlées automatiquement** avant qu'un humain ne les relise :
  validation du YAML par un schéma, détection des doublons, refus des commandes dangereuses
  (`rm -rf /`, `mkfs`, `dd of=/dev/sda`, `DROP DATABASE`…) qui ne portent pas d'avertissement explicite.

### Public et valeur

| Pour qui | Ce que CheatOps apporte |
|---|---|
| Admin junior / alternant | Des commandes expliquées, avec un exemple réel et le risque associé |
| Admin confirmé | Un endroit où partager ses astuces et les retrouver depuis n'importe quel poste |
| Équipe | Une base commune, versionnée, relue, qu'on peut forker pour un usage interne |

### Format d'une fiche

```yaml
# commandes/linux/linux-ss-ports-ecoute.yaml
id: linux-ss-ports-ecoute
outil: linux
titre: Lister les ports en écoute et les processus associés
commande: ss -tulpn
explication: >
  Affiche les sockets TCP (-t) et UDP (-u) en écoute (-l), avec le processus
  propriétaire (-p) et sans résolution de noms (-n). Remplace netstat.
exemple: |
  $ sudo ss -tulpn | grep :443
  tcp LISTEN 0 511 0.0.0.0:443 0.0.0.0:* users:(("nginx",pid=812,fd=6))
risque: aucun
tags: [reseau, diagnostic]
auteur: equipe-cheatops
```

## Maquette

Une maquette de la page d'accueil et d'une fiche est disponible dans [`docs/maquette/`](docs/maquette/) :
ouvrir [`maquette.html`](docs/maquette/maquette.html) dans un navigateur, ou voir la capture ci-dessous.

![Maquette de CheatOps](docs/maquette/maquette.png)

## Contribuer

Toutes les contributions passent par Git : il n'y a ni formulaire d'administration ni base de données.
Trois parcours sont proposés selon l'aisance du contributeur.

### Parcours 1 : pull request (recommandé)

```bash
# 1. Forker le dépôt sur GitHub, puis cloner son fork
git clone https://github.com/<pseudo>/TRDE512-Integration-continue-atelier-1.git cheatops
cd cheatops

# 2. Créer une branche nommée d'après la fiche
git switch -c fiche/linux-ss-ports-ecoute

# 3. Copier une fiche existante comme modèle et la remplir
cp commandes/linux/linux-ss-ports-ecoute.yaml commandes/<outil>/<outil>-<nom-court>.yaml

# 4. Vérifier en local (mêmes contrôles que la CI)
pip install -r requirements.txt
python scripts/valider.py commandes/<outil>/<outil>-<nom-court>.yaml

# 5. Commiter avec un message explicite et pousser
git add commandes/<outil>/<outil>-<nom-court>.yaml
git commit -m "feat(<outil>): ajouter la fiche <nom-court>"
git push -u origin fiche/<outil>-<nom-court>
```

6. Ouvrir la pull request vers `main` : le [modèle de PR](.github/PULL_REQUEST_TEMPLATE.md) rappelle la checklist.

Règles d'une fiche :

- un fichier = une commande, nommé `<outil>-<nom-court>.yaml` et rangé dans `commandes/<outil>/` ;
- l'`id` est identique au nom du fichier ;
- `risque` vaut `aucun` (lecture seule), `prudence` (modifie l'état) ou `destructif` (perte de données ou coupure) ;
- `avertissement` est obligatoire dès que le risque n'est pas `aucun` ;
- l'exemple est réel et anonymisé (pas d'IP publique, de mot de passe ou de nom de client).

### Parcours 2 : édition en ligne

Chaque fiche du site porte un lien **Modifier cette fiche** qui ouvre l'éditeur GitHub.
GitHub crée automatiquement le fork, la branche et la pull request : idéal pour corriger une coquille.

### Parcours 3 : sans Git, par issue

Le formulaire [Proposer une commande](.github/ISSUE_TEMPLATE/proposer-commande.yml) demande l'outil, la commande,
l'explication, l'exemple et le risque. Un mainteneur (ou un assistant IA avec le skill
[`contribuer-commande`](skills/contribuer-commande/)) convertit l'issue en pull request en citant l'auteur.
Le formulaire [Signaler une erreur](.github/ISSUE_TEMPLATE/signaler-erreur.yml) est lié depuis chaque fiche.

### Cycle de vie d'une contribution

```mermaid
flowchart LR
  A[PR ouverte] --> B[accueil.yml<br/>labels outil:* et premiere-contribution]
  B --> C[valider-pr.yml<br/>schéma · doublons · dangers · build]
  C -- rouge --> D[Contributeur corrige<br/>nouveaux commits]
  D --> C
  C -- vert --> E[Relecture mainteneur<br/>commandes GitOps]
  E -- /approve --> F[Squash merge sur main]
  E -- /reject motif --> G[PR fermée avec réponse type]
  F --> H[publier-site.yml<br/>MkDocs → GitHub Pages]
```

### Contrôles automatiques (prétraitements)

| Contrôle | Outil | Bloquant |
|---|---|---|
| YAML lisible et conforme au [schéma](schema/commande.schema.json) | `scripts/valider.py` + `jsonschema` | oui |
| `id` = nom du fichier, `outil` = dossier | `scripts/valider.py` | oui |
| Doublon (même `id`, ou même commande normalisée pour le même outil) | `scripts/valider.py` | oui |
| Commande dangereuse (`rm -rf /`, `mkfs`, `dd of=/dev/sdX`, `DROP DATABASE`, `write erase`…) sans `risque: destructif` ni `avertissement` | [`scripts/commandes_dangereuses.yaml`](scripts/commandes_dangereuses.yaml) | oui |
| Le site se construit sans avertissement | `mkdocs build --strict` | oui |

### Commandes GitOps

Les mainteneurs (droits *write* sur le dépôt) modèrent en commentant la pull request.
Le workflow [`commandes-gitops.yml`](.github/workflows/commandes-gitops.yml) exécute la commande et réagit 👍 au commentaire.

| Commande | Effet |
|---|---|
| `/welcome` | Message d'accueil pour un nouveau contributeur, label `premiere-contribution` |
| `/approve` | Label `approuve` puis *squash merge* si tous les contrôles sont verts et la PR n'est pas en attente |
| `/hold` · `/unhold` | Ajoute ou retire le label `en-attente`, qui bloque `/approve` |
| `/risque aucun\|prudence\|destructif` | Étiquette le niveau de risque constaté à la relecture |
| `/label <nom>` | Ajoute un label libre (`a-completer`, `a-tester`…) |
| `/reject doublon\|dangereux\|hors-sujet\|incomplet` | Ferme la PR avec la réponse type correspondante |

Un non-mainteneur qui tente une commande reçoit un 👎 et un message d'explication.

## Crédits
Projet conçu et maintenu par :
- Enzo PB.
- Alexandre B.
- Fazuldine M.
