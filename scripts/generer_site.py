#!/usr/bin/env python3
"""Génère les pages Markdown du site MkDocs à partir des fiches YAML.

    python scripts/generer_site.py && mkdocs build

Les pages sont écrites dans build/docs/ (ignoré par Git) : le YAML reste la
seule source de vérité, le site n'est jamais modifié à la main.
"""
from __future__ import annotations

import shutil
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "build" / "docs"
DEPOT = "https://github.com/enzopao-epsi/TRDE512-Integration-continue-atelier-1"

NOMS_OUTILS = {
    "linux": "Linux", "powershell": "PowerShell", "cisco-ios": "Cisco IOS",
    "docker": "Docker", "postgresql": "PostgreSQL",
}
BADGES = {"aucun": "🟢 sans risque", "prudence": "🟠 prudence", "destructif": "🔴 destructif"}
LANGAGES = {"linux": "bash", "powershell": "powershell", "cisco-ios": "text",
            "docker": "bash", "postgresql": "bash"}


def bloc(texte: str, langage: str) -> str:
    return f"```{langage}\n{texte.rstrip()}\n```\n"


def rendre_fiche(fichier: Path, fiche: dict) -> str:
    """Section Markdown d'une fiche ; l'ancre est l'id de la fiche."""
    langage = LANGAGES.get(fiche["outil"], "text")
    lignes = [
        f"## {fiche['titre']} {{#{fiche['id']}}}\n",
        f"{BADGES[fiche['risque']]} · " + " ".join(f"`#{t}`" for t in fiche.get("tags", [])) + "\n",
        bloc(fiche["commande"], langage),
        fiche["explication"].strip() + "\n",
    ]
    if fiche.get("avertissement"):
        lignes.append('!!! danger "Avertissement"\n    ' + fiche["avertissement"].strip() + "\n")
    lignes += ["**Exemple**\n", bloc(fiche["exemple"], langage)]
    chemin = fichier.relative_to(RACINE).as_posix()
    lignes.append(
        f"<small>Proposé par [@{fiche['auteur']}](https://github.com/{fiche['auteur']}) · "
        f"[Modifier cette fiche]({DEPOT}/edit/main/{chemin}) · "
        f"[Signaler une erreur]({DEPOT}/issues/new?template=signaler-erreur.yml&title=[{fiche['id']}])</small>\n"
    )
    return "\n".join(lignes)


def main() -> None:
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir(parents=True)

    par_outil: dict[str, list[tuple[Path, dict]]] = {}
    for fichier in sorted((RACINE / "commandes").glob("*/*.yaml")):
        fiche = yaml.safe_load(fichier.read_text(encoding="utf-8"))
        par_outil.setdefault(fiche["outil"], []).append((fichier, fiche))

    total = sum(len(v) for v in par_outil.values())
    accueil = ["# CheatOps\n", "La bonne commande, tout de suite. "
               f"**{total} fiches** relues par la communauté.\n", "| Outil | Fiches |", "|---|---|"]
    for outil, nom in NOMS_OUTILS.items():
        fiches = sorted(par_outil.get(outil, []), key=lambda f: f[1]["titre"])
        accueil.append(f"| [{nom}]({outil}.md) | {len(fiches)} |")
        page = [f"# {nom}\n"] + [rendre_fiche(f, d) for f, d in fiches]
        (SORTIE / f"{outil}.md").write_text("\n".join(page), encoding="utf-8")
    accueil.append(f"\n[Proposer une commande]({DEPOT}#contribuer){{ .md-button .md-button--primary }}")
    (SORTIE / "index.md").write_text("\n".join(accueil) + "\n", encoding="utf-8")
    print(f"{total} fiches générées dans {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
