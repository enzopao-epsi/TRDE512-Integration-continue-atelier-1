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
Quatre parcours sont proposés selon l'aisance du contributeur ; tous aboutissent à une pull request,
qui passe par les mêmes contrôles automatiques et la même relecture.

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

### Parcours 3 : formulaire sur le site

La page **Proposer une commande** du site affiche un formulaire (outil, titre, commande, explication,
exemple, risque, tags, sources). Pendant la saisie, il vérifie les mêmes règles que le schéma et
fabrique la fiche YAML au bon format, avec un aperçu. Deux boutons :

- **Créer la pull request** : ouvre l'éditeur GitHub avec le fichier `commandes/<outil>/<id>.yaml`
  déjà rempli ; GitHub crée le fork, la branche et la pull request ;
- **Proposer sans Git** : ouvre le formulaire d'issue pré-rempli (parcours 4).

Le site restant statique, rien n'est enregistré sans passer par GitHub : la contribution est toujours
contrôlée par la CI puis relue. Code : [`apparence/javascripts/proposer.js`](apparence/javascripts/proposer.js).

### Parcours 4 : sans Git, par issue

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

## Modération des contributions

En cas d'afflux de contributions, les relecteurs bénévoles deviennent le goulot d'étranglement.
Les options ci-dessous sont classées **par priorité décroissante** : les premières protègent les
utilisateurs du site (sécurité), les suivantes font gagner du temps aux relecteurs, les dernières
améliorent la qualité sur le long terme. Les options 1 à 4 sont déjà implémentées dans ce dépôt.

| # | Option | Valeur principale | Effort | État |
|---|---|---|---|---|
| 1 | Détection des commandes dangereuses | Sécurité des lecteurs | Faible | ✅ implémentée |
| 2 | Validation par schéma | Zéro relecture de forme | Faible | ✅ implémentée |
| 3 | Détection des doublons | Évite les fiches redondantes | Faible | ✅ exacte, ⏳ sémantique |
| 4 | Commandes GitOps et réponses types | Relecture en un commentaire | Moyen | ✅ implémentée |
| 5 | Détection de secrets et données sensibles | Sécurité et RGPD | Faible | ⏳ à faire |
| 6 | Étiquetage et routage automatiques | Le bon relecteur, tout de suite | Faible | ✅ partiel |
| 7 | Score de confiance du contributeur | Relecture allégée pour les habitués | Moyen | ⏳ à faire |
| 8 | Score de qualité de la fiche | Tri de la file d'attente | Moyen | ⏳ à faire |
| 9 | Exécution de la commande en bac à sable | Exemple vérifié | Élevé | ⏳ à faire |
| 10 | Pré-relecture par un assistant IA | Premier avis en quelques secondes | Moyen | ⏳ skill fourni |
| 11 | Limitation de débit et anti-spam | Protège contre les vagues de PR | Faible | ⏳ à faire |
| 12 | Double relecture des fiches destructives | Moins d'erreurs graves | Faible | ⏳ à faire |
| 13 | Signalement et vote communautaires après publication | Correction continue | Moyen | ✅ partiel |

### 1. Détection des commandes dangereuses

- **Description** : refuser toute fiche dont la commande correspond à un motif dangereux
  (`rm -rf /`, `mkfs`, `dd of=/dev/sdX`, fork bomb, `DROP DATABASE`, `Remove-Item -Recurse -Force`,
  `Format-Volume`, `write erase`, `reload`, `docker system prune --volumes`…) si elle n'est pas
  marquée `risque: destructif` avec un `avertissement`.
- **Valeur** : c'est le risque principal d'un aide-mémoire, car un lecteur pressé copie-colle. Une seule
  commande destructive non signalée suffit à ruiner la confiance dans le site. Le contrôle est
  instantané et ne demande aucune expertise au relecteur.
- **Faisabilité** : ✅ facile, déjà en place. Les motifs sont des expressions régulières dans
  [`scripts/commandes_dangereuses.yaml`](scripts/commandes_dangereuses.yaml), enrichies par PR.
  Pistes : analyser la commande avec `bashlex` (Bash) ou l'AST PowerShell pour éviter les
  contournements (`rm -r -f /`, variables), et réutiliser les règles de ShellCheck.

### 2. Validation par schéma

- **Description** : chaque fiche est validée par le [schéma JSON](schema/commande.schema.json) :
  champs obligatoires, longueurs, valeurs autorisées, cohérence `id` / nom de fichier et `outil` / dossier.
- **Valeur** : le relecteur ne regarde plus jamais la forme, seulement le fond. Le contributeur reçoit
  l'erreur exacte dans sa PR (annotations GitHub) sans attendre un humain : c'est environ 80 %
  des allers-retours évités.
- **Faisabilité** : ✅ facile, déjà en place (`jsonschema` dans `scripts/valider.py`, workflow `valider-pr.yml`).
  Piste : brancher le schéma dans VS Code (extension YAML) pour valider pendant la saisie.

### 3. Détection des doublons

- **Description** : refuser une fiche dont l'`id` existe déjà ou dont la commande normalisée
  (casse, espaces, paramètres `<...>`) existe déjà pour le même outil.
- **Valeur** : sur un aide-mémoire, les mêmes commandes populaires (`ss -tulpn`, `docker ps`) seront
  proposées des dizaines de fois. Chaque doublon détecté automatiquement épargne une recherche
  manuelle au relecteur.
- **Faisabilité** : ✅ détection exacte en place. Pistes pour la détection approchée :
  similarité de titres (`rapidfuzz`, seuil à 85 %), puis embeddings des explications pour retrouver
  « la même commande dite autrement » ; en cas de doute, label `doublon-probable` plutôt que refus.

### 4. Commandes GitOps et réponses types

- **Description** : les mainteneurs modèrent en commentant la PR (`/approve`, `/hold`, `/reject doublon`…),
  avec des réponses types bienveillantes et homogènes.
- **Valeur** : une décision prend un commentaire au lieu de plusieurs clics, et fonctionne depuis
  l'application mobile GitHub. Les réponses types évitent de réécrire le même message et gardent un ton
  accueillant. `/approve` ne fusionne que si la CI est verte, ce qui supprime les fusions par erreur.
- **Faisabilité** : ✅ en place avec `actions/github-script`
  ([`commandes-gitops.yml`](.github/workflows/commandes-gitops.yml)). Alternatives : Prow, ou une
  GitHub App dédiée si le volume devient important.

### 5. Détection de secrets et données sensibles

- **Description** : bloquer les exemples qui contiennent un mot de passe, un jeton, une clé privée,
  une IP publique ou un nom de domaine client.
- **Valeur** : les exemples sont copiés depuis de vrais terminaux, donc la fuite accidentelle est probable.
  Elle est grave (RGPD, sécurité) et irréversible une fois l'historique Git public.
- **Faisabilité** : facile. Ajouter `gitleaks` ou `trufflehog` dans `valider-pr.yml`, plus des motifs
  maison dans `valider.py` (IP hors plages privées RFC 1918, `password=`). Activer aussi le
  *secret scanning* et la *push protection* de GitHub.

### 6. Étiquetage et routage automatiques

- **Description** : étiqueter chaque PR par outil (`outil:cisco-ios`), par type (nouvelle fiche,
  correction) et signaler les premières contributions, puis assigner le relecteur spécialiste.
- **Valeur** : un expert réseau ne voit que les fiches Cisco. La file de relecture se filtre en un clic
  et les nouveaux contributeurs reçoivent un accueil soigné.
- **Faisabilité** : ✅ partielle ([`accueil.yml`](.github/workflows/accueil.yml)). Piste : un
  CODEOWNERS par dossier (`/commandes/cisco-ios/ @expert-reseau`) pour l'assignation automatique.

### 7. Score de confiance du contributeur

- **Description** : calculer un score à partir de l'historique du contributeur (PR fusionnées, PR
  rejetées, ancienneté du compte GitHub, signalements reçus).
- **Valeur** : un contributeur avec dix fiches fusionnées sans incident n'a besoin que d'une relecture
  rapide, ce qui concentre l'attention sur les inconnus. Le score sert aussi à proposer de nouveaux
  mainteneurs.
- **Faisabilité** : moyenne. Script dans un workflow qui interroge l'API GitHub
  (`search/issues?q=author:X is:merged`) et pose un label `confiance:haute|moyenne|faible`.
  Il faut prévoir une règle anti-abus : jamais de fusion automatique sur une fiche `destructif`.

### 8. Score de qualité de la fiche

- **Description** : noter chaque fiche de 0 à 100 : longueur et clarté de l'explication, chaque option
  expliquée, exemple avec sortie, tags, sources officielles.
- **Valeur** : trier la file de relecture par score et renvoyer automatiquement les fiches sous un
  seuil avec une liste de points à améliorer, avant toute relecture humaine.
- **Faisabilité** : moyenne. Heuristiques simples dans `valider.py` (chaque `-x` de la commande
  apparaît-il dans l'explication ?), avec le résultat publié en commentaire de PR.

### 9. Exécution de la commande en bac à sable

- **Description** : exécuter les commandes non destructives dans un conteneur jetable pour vérifier
  qu'elles existent et que la syntaxe est acceptée.
- **Valeur** : garantit qu'une commande « fonctionne vraiment » et détecte les options inventées ou
  obsolètes, ce qui est le contrôle de fond le plus coûteux pour un humain.
- **Faisabilité** : élevée. Possible pour Linux, Docker (service `docker:dind`) et PostgreSQL
  (service `postgres` dans GitHub Actions, avec `--help` ou `EXPLAIN` pour la syntaxe). Difficile pour
  Cisco IOS (émulateur sous licence) et partiellement possible pour PowerShell (`pwsh` sur Linux).

### 10. Pré-relecture par un assistant IA

- **Description** : un assistant IA relit la PR avec le skill
  [`moderer-contribution`](skills/moderer-contribution/) : exactitude technique, clarté, risque
  sous-estimé. Il propose une décision et une réponse type, mais ne fusionne jamais seul.
- **Valeur** : un premier avis argumenté en quelques secondes, utile surtout la nuit et le week-end.
  Le relecteur humain valide ou corrige au lieu de partir de zéro.
- **Faisabilité** : moyenne. Une action GitHub déclenchée sur `pull_request` appelle un modèle de
  langage avec le skill et le diff, puis commente la PR. Les limites sont le coût par PR et les
  hallucinations possibles : l'avis IA reste consultatif.

### 11. Limitation de débit et anti-spam

- **Description** : limiter le nombre de PR ouvertes par contributeur (par exemple 5) et par compte de
  moins de 30 jours, et fermer les PR sans fiche valide après 14 jours.
- **Valeur** : protège la file de relecture contre les vagues de PR (Hacktoberfest, bots, spam SEO).
- **Faisabilité** : facile. Workflow qui compte les PR ouvertes de l'auteur, plus `actions/stale`
  pour les PR abandonnées. Les *interaction limits* de GitHub sont disponibles en cas d'attaque.

### 12. Double relecture des fiches destructives

- **Description** : une fiche `risque: destructif` exige deux approbations de mainteneurs différents.
- **Valeur** : ce sont les fiches où une erreur coûte le plus cher, et un deuxième regard y est rentable.
- **Faisabilité** : facile. `/approve` compte les labels `approuve-par:<pseudo>` distincts avant de
  fusionner si la PR porte `risque:destructif`. Alternative : règle de protection de branche à deux revues.

### 13. Signalement et vote communautaires après publication

- **Description** : chaque fiche publiée a un lien **Signaler une erreur** (issue pré-remplie) et
  pourrait recevoir des votes « utile / obsolète ».
- **Valeur** : la modération continue après la fusion. Les commandes obsolètes (`ifconfig`, `netstat`)
  remontent d'elles-mêmes et les fiches les plus utiles peuvent être mises en avant.
- **Faisabilité** : ✅ signalement en place via le [formulaire d'issue](.github/ISSUE_TEMPLATE/signaler-erreur.yml).
  Pour les votes sans serveur, utiliser `giscus` (GitHub Discussions) avec les réactions comme votes,
  agrégées par un workflow planifié.

## Skills pour assistants IA

Le dossier [`skills/`](skills/) fournit des compétences prêtes à l'emploi pour déléguer à une IA les
procédures décrites ci-dessus. Chaque dossier contient un `skill.md` et ses documents d'appui.

| Skill | Procédure | Documents joints |
|---|---|---|
| [`contribuer-commande`](skills/contribuer-commande/skill.md) | Rédiger, valider et proposer une fiche (ou convertir une issue en PR) | modèle de fiche commenté, checklist |
| [`moderer-contribution`](skills/moderer-contribution/skill.md) | Relire une PR, la noter, choisir la commande GitOps et la réponse | grille d'évaluation sur 20, réponses types |
| [`traiter-signalement`](skills/traiter-signalement/skill.md) | Trier et corriger une fiche signalée après publication | réponses types |

## Structure du dépôt

```text
commandes/<outil>/<id>.yaml   fiches (source de vérité du site)
schema/                       schéma JSON d'une fiche
scripts/valider.py            prétraitements : schéma, doublons, commandes dangereuses
scripts/generer_site.py       génération des pages MkDocs depuis le YAML
skills/                       skills IA de contribution et de modération
docs/maquette/                maquette du site
apparence/                    logo, couleurs (CSS) et formulaire « Proposer une commande » (JS)
.github/                      workflows CI, commandes GitOps, modèles d'issues et de PR
```

Construire le site en local :

```bash
pip install -r requirements.txt
python scripts/generer_site.py && mkdocs serve
```

## Crédits
Projet conçu et maintenu par :
- Enzo PB.
- Alexandre B.
- Fazuldine M.
