"""Génère les pages Markdown du site MkDocs à partir des fiches YAML.

    python scripts/generer_site.py && mkdocs build

Les pages sont écrites dans build/docs/ (ignoré par Git) : le YAML reste la
seule source de vérité, le site n'est jamais modifié à la main.
Le dossier apparence/ (logo, CSS, JavaScript) est copié dans build/docs/assets/.
"""
from __future__ import annotations

import html
import shutil
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "build" / "docs"
DEPOT = "https://github.com/enzopao-epsi/TRDE512-Integration-continue-atelier-1"
BRANCHE = "main"

NOMS_OUTILS = {
    "linux": "Linux", "powershell": "PowerShell",
    "docker": "Docker", "postgresql": "PostgreSQL",
}
# Seuls les outils ci-dessus ont un onglet, une carte sur l'accueil et une entrée dans le formulaire.
# Les fiches d'un outil absent de cette liste (ex. cisco-ios) restent dans le dépôt mais ne sont pas publiées.
ICONES = {
    "linux": ":simple-linux:", "powershell": ":material-powershell:",
    "docker": ":simple-docker:", "postgresql": ":simple-postgresql:",
}
RISQUES = {"aucun": "sans risque", "prudence": "prudence", "destructif": "destructif"}
ADMONITIONS = {"prudence": "warning", "destructif": "danger"}
LANGAGES = {"linux": "bash", "powershell": "powershell",
            "docker": "bash", "postgresql": "bash"}


def bloc(texte: str, langage: str, titre: str = "") -> str:
    entete = f'```{langage} title="{titre}"' if titre else f"```{langage}"
    return f"{entete}\n{texte.rstrip()}\n```\n"


def indenter(texte: str) -> str:
    """Indente un bloc pour le placer dans une admonition ou un bloc repliable."""
    return "\n".join("    " + ligne if ligne else "" for ligne in texte.rstrip().split("\n"))


def badges(fiche: dict) -> str:
    risque = fiche["risque"]
    morceaux = [f'<span class="cheatops-risque cheatops-risque--{risque}">{RISQUES[risque]}</span>']
    morceaux += [f'<span class="cheatops-tag">#{html.escape(t)}</span>' for t in fiche.get("tags", [])]
    return '<div class="cheatops-badges">' + "".join(morceaux) + "</div>\n"


def rendre_fiche(fichier: Path, fiche: dict) -> str:
    """Section Markdown d'une fiche ; l'ancre est l'id de la fiche."""
    langage = LANGAGES.get(fiche["outil"], "text")
    lignes = [
        f"## {fiche['titre']} {{#{fiche['id']}}}\n",
        badges(fiche),
        bloc(fiche["commande"], langage, "Commande"),
        fiche["explication"].strip() + "\n",
    ]
    if fiche.get("avertissement"):
        type_admonition = ADMONITIONS.get(fiche["risque"], "warning")
        lignes.append(f'!!! {type_admonition} "Avant de lancer cette commande"\n'
                      + indenter(fiche["avertissement"].strip()) + "\n")
    lignes.append('???+ example "Exemple"\n\n' + indenter(bloc(fiche["exemple"], langage)) + "\n")
    if fiche.get("sources"):
        liens = " · ".join(f"[{s.split('/')[2]}]({s})" for s in fiche["sources"])
        lignes.append(f":material-book-open-variant: Source : {liens}\n")
    chemin = fichier.relative_to(RACINE).as_posix()
    lignes.append(
        f'<div class="cheatops-meta" markdown>:material-account: Proposé par '
        f"[@{fiche['auteur']}](https://github.com/{fiche['auteur']}) · "
        f":material-pencil: [Modifier cette fiche]({DEPOT}/edit/{BRANCHE}/{chemin}) · "
        f":material-flag: [Signaler une erreur]({DEPOT}/issues/new?template=signaler-erreur.yml&title=[{fiche['id']}])"
        "</div>\n"
    )
    return "\n".join(lignes)


def page_accueil(par_outil: dict[str, list[tuple[Path, dict]]]) -> str:
    fiches = [f for v in par_outil.values() for _, f in v]
    total = len(fiches)
    auteurs = len({f["auteur"] for f in fiches})
    destructives = sum(f["risque"] == "destructif" for f in fiches)
    outils = sum(1 for o in NOMS_OUTILS if par_outil.get(o))

    cartes = []
    for outil, nom in NOMS_OUTILS.items():
        liste = sorted(par_outil.get(outil, []), key=lambda f: f[1]["titre"])
        tags = sorted({t for _, f in liste for t in f.get("tags", [])})[:3]
        detail = f"{len(liste)} fiche{'s' if len(liste) > 1 else ''}" + (f" · {', '.join(tags)}" if tags else "")
        cartes.append(
            f"-   {ICONES[outil]}{{ .lg .middle }} __{nom}__\n\n"
            f"    ---\n\n    {detail}\n\n"
            f"    [:octicons-arrow-right-24: Voir les fiches]({outil}.md)\n"
        )

    return f"""---
hide:
  - navigation
  - toc
---

<div class="cheatops-hero" markdown>

# La bonne commande, **tout de suite**.

Les aide-mémoires des admins système et réseau : chaque commande est expliquée,
chaque commande risquée est signalée, et tout est relu par la communauté.

[:material-console: Parcourir les fiches](linux.md){{ .md-button .md-button--primary }}
[:material-plus: Proposer une commande](proposer.md){{ .md-button }}

</div>

<div class="cheatops-chiffres">
<div><strong>{total}</strong><span>fiches publiées</span></div>
<div><strong>{outils}</strong><span>outils couverts</span></div>
<div><strong>{auteurs}</strong><span>contributeur{'s' if auteurs > 1 else ''}</span></div>
<div><strong>{destructives}</strong><span>commande{'s' if destructives > 1 else ''} destructive{'s' if destructives > 1 else ''} signalée{'s' if destructives > 1 else ''}</span></div>
</div>

## Choisir un outil

<div class="grid cards" markdown>

{chr(10).join(cartes)}
</div>

## Comment ça marche

<ol class="cheatops-etapes" markdown>
<li markdown>**Proposez** une commande avec le [formulaire](proposer.md) ou par pull request.</li>
<li markdown>**La CI vérifie** automatiquement le format, les doublons, les commandes dangereuses.</li>
<li markdown>**Un mainteneur relit** puis valide avec `/approve`.</li>
<li markdown>**Le site est republié** tout seul, en moins de deux minutes.</li>
</ol>
"""


def page_proposer() -> str:
    options_outils = "".join(f'<option value="{o}">{n}</option>' for o, n in NOMS_OUTILS.items())
    return f"""---
hide:
  - toc
---

# Proposer une commande

Remplissez le formulaire : la fiche est fabriquée au bon format pendant que vous tapez.
Le bouton **Créer la pull request** ouvre GitHub avec le fichier déjà rempli ; GitHub crée
la copie du dépôt et la pull request pour vous. La fiche est ensuite vérifiée par la CI puis
relue par un mainteneur avant d'apparaître sur le site.

!!! info "Pas de compte GitHub ?"
    Il en faut un pour contribuer (gratuit). Sans connaître Git, utilisez le bouton
    **Proposer sans Git** : un mainteneur transformera votre proposition en fiche.

<form id="cheatops-form" class="cheatops-form" data-depot="{DEPOT}" data-branche="{BRANCHE}" novalidate>
<div class="ligne">
<label>Outil<select id="outil" required><option value="">Choisir…</option>{options_outils}</select></label>
<label>Votre pseudo GitHub<small>sans @, il apparaîtra comme auteur</small><input id="auteur" placeholder="fassoolll" autocomplete="username"></label>
</div>
<label>Titre<small>à quoi sert la commande, en commençant par un verbe (10 à 90 caractères)</small>
<input id="titre" placeholder="Lister les ports en écoute et les processus associés" maxlength="90"></label>
<label>Commande<small>une seule ligne ; les valeurs à remplacer entre chevrons, par exemple &lt;service&gt;</small>
<input id="commande" class="code" placeholder="ss -tulpn" maxlength="200" spellcheck="false"></label>
<label>Explication<small>que fait chaque option ? (30 à 800 caractères)</small>
<textarea id="explication" placeholder="Affiche les sockets TCP (-t) et UDP (-u) en écoute (-l)…"></textarea></label>
<label>Exemple réel<small>ce que vous tapez et ce qui s'affiche ; jamais de mot de passe ni d'adresse IP publique</small>
<textarea id="exemple" class="code" placeholder="$ sudo ss -tulpn | grep :443" spellcheck="false"></textarea></label>
<div class="ligne">
<label>Niveau de risque<select id="risque"><option value="">Choisir…</option>
<option value="aucun">Sans risque : ne fait que lire</option>
<option value="prudence">Prudence : modifie l'état</option>
<option value="destructif">Destructif : perte de données ou coupure possible</option></select></label>
<label>Tags<small>séparés par des virgules, 6 maximum</small><input id="tags" placeholder="reseau, diagnostic"></label>
</div>
<label id="bloc-avertissement" hidden>Avertissement<small>ce qui peut mal tourner, et quoi vérifier avant (20 caractères minimum)</small>
<textarea id="avertissement"></textarea></label>
<label>Sources (facultatif)<small>liens vers la documentation officielle, un par ligne</small>
<textarea id="sources" class="code" placeholder="https://man7.org/linux/man-pages/man8/ss.8.html"></textarea></label>
<p class="cheatops-erreurs" id="cheatops-erreurs" role="status"></p>
<div class="cheatops-actions">
<button type="button" id="bouton-pr" class="md-button md-button--primary">Créer la pull request</button>
<button type="button" id="bouton-issue" class="md-button">Proposer sans Git</button>
<button type="button" id="bouton-copier" class="md-button">Copier le YAML</button>
<button type="button" id="bouton-vider" class="md-button">Vider</button>
</div>
</form>

### Aperçu de la fiche

Fichier : <code id="cheatops-chemin">commandes/&lt;outil&gt;/&lt;id&gt;.yaml</code>

<pre><code id="cheatops-apercu"></code></pre>
"""


def main() -> None:
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir(parents=True)
    shutil.copytree(RACINE / "apparence", SORTIE / "assets", ignore=shutil.ignore_patterns("README.md"))

    par_outil: dict[str, list[tuple[Path, dict]]] = {}
    for fichier in sorted((RACINE / "commandes").glob("*/*.yaml")):
        fiche = yaml.safe_load(fichier.read_text(encoding="utf-8"))
        if fiche["outil"] not in NOMS_OUTILS:
            continue  # outil non publié sur le site
        par_outil.setdefault(fiche["outil"], []).append((fichier, fiche))

    for outil, nom in NOMS_OUTILS.items():
        fiches = sorted(par_outil.get(outil, []), key=lambda f: f[1]["titre"])
        entete = f"# {ICONES[outil]} {nom}\n\n{len(fiches)} fiche{'s' if len(fiches) > 1 else ''} · " \
                 f"[:material-plus: Ajouter une commande {nom}](proposer.md)\n"
        page = [entete] + [rendre_fiche(f, d) for f, d in fiches]
        (SORTIE / f"{outil}.md").write_text("\n".join(page), encoding="utf-8")

    (SORTIE / "index.md").write_text(page_accueil(par_outil), encoding="utf-8")
    (SORTIE / "proposer.md").write_text(page_proposer(), encoding="utf-8")
    total = sum(len(v) for v in par_outil.values())
    print(f"{total} fiches générées dans {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
