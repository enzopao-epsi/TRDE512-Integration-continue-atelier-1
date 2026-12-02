// Formulaire « Proposer une commande ».
// Le site est statique : rien n'est enregistré ici. Le formulaire fabrique la fiche YAML
// au format du schéma, puis ouvre GitHub pour créer le fichier (fork + pull request
// automatiques). La fiche passe ensuite par la CI et la relecture, comme toute contribution.
(() => {
  function init() {
    const form = document.getElementById("cheatops-form");
    if (!form || form.dataset.pret) return;   // page sans formulaire, ou déjà initialisée
    form.dataset.pret = "1";

    const depot = form.dataset.depot;
    const branche = form.dataset.branche || "main";
    const $ = (id) => document.getElementById(id);
    const champs = ["outil", "titre", "commande", "explication", "exemple", "risque",
                    "avertissement", "tags", "auteur", "sources"];
    const CLE = "cheatops-brouillon";

    const slug = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
      .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").split("-").slice(0, 6).join("-");
    const liste = (s) => s.split(/[,\n]/).map((x) => x.trim()).filter(Boolean);
    const q = (s) => JSON.stringify(s);   // une chaîne JSON est une chaîne YAML valide
    const bloc = (s) => "|2\n" + s.replace(/\r/g, "").trimEnd().split("\n").map((l) => "  " + l).join("\n");

    function lire() {
      const v = Object.fromEntries(champs.map((c) => [c, $(c).value.trim()]));
      v.tags = liste(v.tags).map((t) => slug(t)).filter(Boolean);
      v.sources = liste(v.sources);
      v.id = v.outil && v.titre ? `${v.outil}-${slug(v.titre)}` : "";
      return v;
    }

    // Mêmes règles que schema/commande.schema.json : la CI refera ces contrôles, et plus.
    function verifier(v) {
      const e = [];
      if (!v.outil) e.push(["outil", "Choisissez l'outil."]);
      if (v.titre.length < 10 || v.titre.length > 90) e.push(["titre", "Le titre doit faire entre 10 et 90 caractères."]);
      if (!v.commande || v.commande.includes("\n") || v.commande.length > 200) e.push(["commande", "La commande tient sur une seule ligne (200 caractères maximum)."]);
      if (v.explication.length < 30 || v.explication.length > 800) e.push(["explication", "L'explication doit faire entre 30 et 800 caractères."]);
      if (v.exemple.length < 5) e.push(["exemple", "Ajoutez un exemple réel (5 caractères minimum)."]);
      if (!v.risque) e.push(["risque", "Indiquez le niveau de risque."]);
      if (v.risque && v.risque !== "aucun" && v.avertissement.length < 20) e.push(["avertissement", "Un avertissement d'au moins 20 caractères est obligatoire pour ce niveau de risque."]);
      if (v.tags.length > 6) e.push(["tags", "6 tags maximum."]);
      if (!/^[A-Za-z0-9-]+$/.test(v.auteur)) e.push(["auteur", "Pseudo GitHub sans @ (lettres, chiffres, tirets)."]);
      if (v.sources.some((s) => !/^https?:\/\//.test(s))) e.push(["sources", "Les sources doivent être des liens http(s)."]);
      if (/(pass(word|wd)?|pwd|secret|token|api[_-]?key)\s*[=:]\s*(?![<$*])\S{4,}/i.test(v.commande + "\n" + v.exemple))
        e.push(["exemple", "On dirait un mot de passe ou un jeton : remplacez-le par <mot-de-passe>."]);
      return e;
    }

    function yaml(v) {
      const l = [
        `id: ${v.id}`, `outil: ${v.outil}`, `titre: ${q(v.titre)}`, `commande: ${q(v.commande)}`,
        `explication: ${bloc(v.explication)}`, `exemple: ${bloc(v.exemple)}`, `risque: ${v.risque}`,
      ];
      if (v.risque !== "aucun" && v.avertissement) l.push(`avertissement: ${bloc(v.avertissement)}`);
      if (v.tags.length) l.push(`tags: [${v.tags.join(", ")}]`);
      l.push(`auteur: ${v.auteur}`);
      if (v.sources.length) l.push("sources:", ...v.sources.map((s) => `  - ${s}`));
      return l.join("\n") + "\n";
    }

    function mettreAJour() {
      const v = lire();
      const erreurs = verifier(v);
      const enErreur = new Set(erreurs.map(([c]) => c));
      champs.forEach((c) => $(c).setAttribute("aria-invalid", enErreur.has(c) && $(c).value !== "" ? "true" : "false"));
      $("bloc-avertissement").hidden = !v.risque || v.risque === "aucun";
      $("cheatops-chemin").textContent = v.id ? `commandes/${v.outil}/${v.id}.yaml` : "commandes/<outil>/<id>.yaml";
      $("cheatops-apercu").textContent = yaml(v);
      $("cheatops-erreurs").textContent = erreurs.length ? "À compléter : " + erreurs.map(([, m]) => m).join(" ") : "";
      $("bouton-pr").disabled = $("bouton-issue").disabled = erreurs.length > 0;
      try { localStorage.setItem(CLE, JSON.stringify(Object.fromEntries(champs.map((c) => [c, $(c).value])))); } catch {}
      return { v, erreurs };
    }

    // Reprendre un brouillon éventuel (même navigateur uniquement).
    try {
      const b = JSON.parse(localStorage.getItem(CLE) || "{}");
      champs.forEach((c) => { if (b[c]) $(c).value = b[c]; });
    } catch {}

    form.addEventListener("input", mettreAJour);
    form.addEventListener("submit", (e) => e.preventDefault());

    $("bouton-pr").addEventListener("click", () => {
      const { v, erreurs } = mettreAJour();
      if (erreurs.length) return;
      const url = `${depot}/new/${branche}?filename=${encodeURIComponent(`commandes/${v.outil}/${v.id}.yaml`)}`
        + `&value=${encodeURIComponent(yaml(v))}`;
      window.open(url, "_blank", "noopener");
    });

    $("bouton-issue").addEventListener("click", () => {
      const { v, erreurs } = mettreAJour();
      if (erreurs.length) return;
      const p = new URLSearchParams({
        template: "proposer-commande.yml", title: `[${v.outil}] ${v.titre}`,
        commande: v.commande, explication: v.explication, exemple: v.exemple,
      });
      window.open(`${depot}/issues/new?${p}`, "_blank", "noopener");
    });

    $("bouton-copier").addEventListener("click", async () => {
      const b = $("bouton-copier");
      try { await navigator.clipboard.writeText($("cheatops-apercu").textContent); b.textContent = "Copié ✓"; }
      catch { b.textContent = "Copie impossible"; }
      setTimeout(() => { b.textContent = "Copier le YAML"; }, 1500);
    });

    $("bouton-vider").addEventListener("click", () => {
      form.reset();
      try { localStorage.removeItem(CLE); } catch {}
      mettreAJour();
    });

    mettreAJour();
  }

  // Material charge les pages sans recharger le navigateur (navigation instantanée) :
  // document$ prévient à chaque nouvelle page.
  if (window.document$) window.document$.subscribe(init);
  else document.addEventListener("DOMContentLoaded", init);
})();
