"""Parcours pro, 2e partie (après 1695 s) : Lucas n'est dans le champ qu'entre ~2730 et ~2830 s.
Prise « c » : recadrage plus à droite (il est au bord du cadre vers 2800-2815 s)."""
exec(open("work/parcours/make_plans.py").read().split("# P1")[0])
TMc = TM
BASE["prises"]["c"] = SRC
BASE["vf"]["c"] = "crop=1080:1920:1080:570," + TM
BASE["cadres"]["c"] = {"L": {"origin": "75% 27%", "tight_scale": 1.3, "wide_scale": 1.0}}
OFF["c"] = 4000

# P6 — reconversion : on ne repart jamais de zéro, puis les 3 paliers (court / moyen / long terme).
reel("reel-parcours-jamais-de-zero", "On ne repart jamais de zéro", [
  M("c", 2802.8, 2806.48, "serre"),                       # m00 hook
  M("c", 2806.66, 2816.38, "large", [2811.4]),            # m01 tu sais faire décoller une activité, manager
  M("b", 2712.0, 2714.84, "serre", None,
    "_ Trois paliers logiques et progressifs."),           # m02 (Lucas hors champ : couvert par la frise)
  M("b", 2714.98, 2719.26, "serre"),                      # m03 court terme : CQP, carte pro (couvert)
  M("b", 2740.12, 2744.86, "serre"),                      # m04 moyen terme : spécialisation
  M("b", 2766.12, 2769.70, "large"),                      # m05 long terme : pourquoi pas ouvrir son studio
 ], ["jamais de zéro", "reconvertit", "décoller une activité", "manager des équipes", "trois paliers",
     "carte pro", "spécialisation", "certification", "son propre studio"],
 schemas=[{"type": "timeline", "morceau": 2, "at": 2712.0, "dur": 7.25, "titre": "TA TRAJECTOIRE",
           "etapes": [{"icone": "diplome", "titre": "Court terme · 0-12 mois", "texte": "CQP, carte pro"},
                      {"icone": "cible", "titre": "Moyen terme · 1-3 ans", "texte": "se spécialiser"},
                      {"icone": "societe", "titre": "Long terme · 3 ans et +", "texte": "entreprendre"}],
           "temps": [2712.3, 2714.0, 2715.6]}])

# Correction : whisper entendait « obtenir un carton » au lieu de « carte pro ».
import json as _j
_f = "videos/reel-parcours-jamais-de-zero/plan.json"; _p = _j.load(open(_f))
_p["morceaux"][3]["texte"] = "Court terme, de 0 à 12 mois, sécurisé, consolidé : valider son CQP, obtenir sa carte pro."
_j.dump(_p, open(_f, "w"), ensure_ascii=False, indent=1)
