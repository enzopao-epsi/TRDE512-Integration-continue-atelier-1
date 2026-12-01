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
# commandes/linux/ss-ports-ecoute.yaml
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

## Crédits
Projet conçu et maintenu par :
- Enzo PB.
- Alexandre B.
- Fazuldine M.
