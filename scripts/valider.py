#!/usr/bin/env python3
"""Prétraitement des contributions CheatOps.

Lancé par la CI sur chaque pull request (et utilisable en local) :

    python scripts/valider.py            # valide toutes les fiches
    python scripts/valider.py f1.yaml    # valide seulement certains fichiers

Contrôles effectués, dans l'ordre :
  1. le YAML est lisible et respecte schema/commande.schema.json ;
  2. l'id correspond au nom du fichier et l'outil au dossier parent ;
  3. pas de doublon : même id, ou même commande normalisée pour le même outil ;
  4. une commande qui correspond à un motif de scripts/commandes_dangereuses.yaml
     doit être marquée 'risque: destructif' et porter un avertissement.

Code de sortie 0 si tout est valide, 1 sinon. Les erreurs sont écrites au format
des annotations GitHub Actions (::error file=...::) pour s'afficher dans la PR.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

RACINE = Path(__file__).resolve().parent.parent
DOSSIER_FICHES = RACINE / "commandes"
SCHEMA = json.loads((RACINE / "schema" / "commande.schema.json").read_text(encoding="utf-8"))
MOTIFS = yaml.safe_load((RACINE / "scripts" / "commandes_dangereuses.yaml").read_text(encoding="utf-8"))["motifs"]


def normaliser(commande: str) -> str:
    """Rend deux écritures d'une même commande comparables (espaces, casse, placeholders)."""
    commande = re.sub(r"<[^>]+>", "<x>", commande)  # <service>, <hote>... -> <x>
    return re.sub(r"\s+", " ", commande).strip().lower()


def erreur(fichier: Path, message: str) -> str:
    return f"::error file={fichier.relative_to(RACINE)}::{message}"


def charger(fichier: Path) -> tuple[dict | None, list[str]]:
    try:
        donnees = yaml.safe_load(fichier.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return None, [erreur(fichier, f"YAML invalide : {exc}")]
    if not isinstance(donnees, dict):
        return None, [erreur(fichier, "le fichier doit contenir un objet YAML")]
    return donnees, []


def verifier_fiche(fichier: Path, fiche: dict) -> list[str]:
    erreurs = []
    # 1. Schéma
    for e in Draft202012Validator(SCHEMA).iter_errors(fiche):
        chemin = ".".join(str(p) for p in e.path) or "(racine)"
        erreurs.append(erreur(fichier, f"schéma : {chemin} : {e.message}"))
    # 2. Cohérence nom de fichier / dossier
    if fiche.get("id") and fiche["id"] != fichier.stem:
        erreurs.append(erreur(fichier, f"l'id '{fiche['id']}' doit être identique au nom du fichier '{fichier.stem}'"))
    if fiche.get("outil") and fiche["outil"] != fichier.parent.name:
        erreurs.append(erreur(fichier, f"l'outil '{fiche['outil']}' doit correspondre au dossier '{fichier.parent.name}'"))
    # 4. Commandes dangereuses
    commande = str(fiche.get("commande", ""))
    for motif in MOTIFS:
        if re.search(motif["regex"], commande, re.IGNORECASE):
            if fiche.get("risque") != "destructif" or not fiche.get("avertissement"):
                erreurs.append(erreur(
                    fichier,
                    f"commande dangereuse détectée ({motif['nom']}) : "
                    "ajouter 'risque: destructif' et un champ 'avertissement'",
                ))
            break
    return erreurs


def verifier_doublons(fiches: dict[Path, dict], cibles: set[Path]) -> list[str]:
    """Signale le doublon sur le fichier proposé, pas sur la fiche déjà publiée :
    les fichiers hors cible (catalogue existant) sont parcourus en premier."""
    erreurs, ids, commandes = [], {}, {}
    for fichier, fiche in sorted(fiches.items(), key=lambda kv: (kv[0] in cibles, kv[0])):
        id_ = fiche.get("id")
        if id_ in ids:
            erreurs.append(erreur(fichier, f"doublon : l'id '{id_}' existe déjà dans {ids[id_].relative_to(RACINE)}"))
        ids.setdefault(id_, fichier)
        cle = (fiche.get("outil"), normaliser(str(fiche.get("commande", ""))))
        if cle in commandes:
            erreurs.append(erreur(fichier, f"doublon probable : même commande que {commandes[cle].relative_to(RACINE)}"))
        commandes.setdefault(cle, fichier)
    return erreurs


def main(arguments: list[str]) -> int:
    tous = sorted(DOSSIER_FICHES.glob("*/*.yaml"))
    # Les doublons se cherchent toujours sur l'ensemble du catalogue,
    # mais on ne signale que les fichiers demandés.
    cibles = {Path(a).resolve() for a in arguments} if arguments else set(tous)

    fiches, erreurs = {}, []
    for fichier in tous:
        fiche, errs = charger(fichier)
        if fiche is not None:
            fiches[fichier] = fiche
        if fichier in cibles:
            erreurs += errs
            if fiche is not None:
                erreurs += verifier_fiche(fichier, fiche)
    erreurs += [e for e in verifier_doublons(fiches, cibles)
                if any(f"file={c.relative_to(RACINE)}::" in e for c in cibles)]

    for e in erreurs:
        print(e)
    print(f"{len(cibles)} fiche(s) vérifiée(s), {len(erreurs)} erreur(s).")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
