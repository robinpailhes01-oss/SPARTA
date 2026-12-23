"""Reels tirés de l'intervention « Parcours pro » de Lucas (Sparta Académie, 1 h, 4K HDR, même salle que Mindset).
La caméra change de place vers 650 s : avant, Lucas est à droite (prises « a » serré, « wa » large) ; après, à gauche (« b », « wb »).
Sans musique, appel Académie à la fin."""
import json, os
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
SRC = "rushes/interventions/parcours.mov"
W = "scale=1080:1920:flags=lanczos," + TM
BASE = {"fps": 30, "modele": "large-v3", "prises": {"a": SRC, "b": SRC, "wa": SRC, "wb": SRC},
        "vf": {"a": "crop=1080:1920:950:570," + TM, "b": "crop=1080:1920:120:570," + TM, "wa": W, "wb": W},
        "cadres": {"a": {"L": {"origin": "50% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "b": {"L": {"origin": "50% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "wa": {"L": {"origin": "69% 27%", "tight_scale": 1.6, "wide_scale": 1.0}},
                   "wb": {"L": {"origin": "30% 27%", "tight_scale": 1.6, "wide_scale": 1.0}}}}
OFF = {"a": 0, "b": 1000, "wa": 2000, "wb": 3000}
SG = "rushes/coaching/smallgroup.mp4"
def crop(cx): return f"crop=608:1080:{int(min(max(cx * 1920 - 304, 0), 1312))}:0,"
EDL = {"cap_style": "epure", "cap_max_chars": 26, "sch_plein": True,
       "end_card": {"logo": "assets/brand/logo_academie_or_blanc.png", "dur": 2.4}}
def M(p, a, b, cad, flips=None, texte=None):
    d = {"prise": p, "in": a, "out": b, "qui": "L", "cadrage": cad}
    if flips: d["flips"] = flips
    if texte: d["texte"] = texte
    return d
def reel(nom, titre, morceaux, keywords, broll=(), schemas=(), edl=None):
    sch = []
    for s in schemas:
        o = OFF[morceaux[s["morceau"]]["prise"]]; s = dict(s)
        for k in ("temps", "verdicts"):
            if k in s: s[k] = [round(x + o, 3) for x in s[k]]
        sch.append(s)
    p = {**BASE, "title": titre + " — Sparta Académie", "morceaux": morceaux, "broll": list(broll), "schemas": sch,
         "edl": {**EDL, **(edl or {}), "keywords": keywords}}
    os.makedirs(f"videos/{nom}", exist_ok=True)
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
    print(nom, round(sum(m["out"] - m["in"] for m in morceaux), 1), "s de parole")

# P1 — d'abord la compétence, ensuite la formation (le titre de sa diapo).
reel("reel-parcours-competence", "D'abord la compétence", [
  # 22/12 retours de Robin : mots entiers (« formation », « compétences », « adaptée ») et blancs retirés.
  M("a", 104.7, 106.75, "serre"),                 # m00 hook
  M("wa", 60.9, 62.55, "large"),                  # m01 c'est une étape dans le parcours ?
  M("a", 64.4, 65.6, "serre"),                    # m02 c'est une seule étape (2 s de blanc retirées)
  M("a", 66.7, 68.0, "large"),                    # m03 on se met en règle,
  M("a", 68.4, 69.15, "serre"),                   # m04 comme le bac,
  M("a", 70.45, 71.8, "large"),                   # m05 il faut se spécialiser
  M("a", 72.1, 76.8, "serre"),                    # m06 votre projet doit évoluer avec vos compétences
  M("wa", 107.65, 108.85, "large"),               # m07 mauvaise logique,
  M("wa", 109.25, 114.8, "serre", [111.4]),      # m08 la mode Instagram
  M("a", 116.2, 126.3, "large"),                  # m09 bonne logique : projet à 3 ans → certification adaptée
  M("a", 127.1, 127.7, "serre"),                  # m10 donc
  M("a", 128.05, 129.95, "large"),                # m11 d'abord la stratégie avant l'opportunité
 ], ["la compétence", "la formation", "une seule étape", "se spécialiser", "vos compétences", "opportuniste", "la mode",
     "stratégique", "certification adaptée", "la stratégie", "l'opportunité"],
 schemas=[{"type": "flow", "morceau": 9, "at": 116.3, "dur": 9.9, "titre": "BONNE LOGIQUE", "echelle": 0.62,
           "etapes": [["Un projet à 3 ans"], ["La compétence qui manque"], ["La certification adaptée"]],
           "temps": [117.6, 122.4, 124.8]}], edl={"sch_plein": False, "sch_haut": True})

# P2 — tu ne sais pas ce que tu ne sais pas : rester humble et continuer à se former.
reel("reel-parcours-niveau", "Tu ne sais pas ce que tu ne sais pas", [
  M("a", 427.2, 431.0, "serre", [429.0]),        # m00 hook
  M("wa", 258.7, 262.0, "large"),                 # m01 vous vous mettez 4 sur 5, attention
  M("a", 263.3, 268.55, "serre", [265.8]),       # m02 ça nous a pris des années de terrain
  M("a", 421.1, 426.55, "large"),                 # m03 quelqu'un de plus haut niveau vous mettrait 1 sur 5
  M("wa", 296.6, 305.85, "serre", [299.5]),      # m04 (22/12 : jusqu'à « il n'y a pas longtemps », fin moins brutale) 10 ans de coaching et encore des formations
 ], ["ce que vous ne savez pas", "on est loin", "4 sur 5", "attention", "années de terrain", "standards", "1 sur 5",
     "on en apprend toujours", "10 ans", "des formations"],
 schemas=[{"type": "bars", "morceau": 3, "at": 421.2, "dur": 7.0, "titre": "TA NOTE EN TECHNIQUE",
           "lignes": [["Ce que tu penses", "4 / 5", 0.8], ["Vu par plus fort que toi", "1 / 5", 0.2]],
           "temps": [421.6, 423.6]}])

# P3 — la veille, ce n'est pas scroller sur Insta (la méthode en étapes).
reel("reel-parcours-veille", "La veille, ce n'est pas scroller", [
  M("wb", 644.5, 646.6, "large", None, None),    # m00 hook : faire la veille n'est pas scroller sur Insta ou TikTok
  M("wb", 647.7, 660.35, "large"),                # m01 une question précise, 3 à 5 sources fiables (Lucas arrive dans le champ)
  M("b", 660.8, 666.75, "serre", [663.2]),       # m02 l'IA, pour la veille et les études de marché
  M("b", 668.1, 674.45, "large", [671.3]),       # m03 30 minutes par semaine, un créneau fixe
  M("b", 675.9, 686.35, "serre", [680.0]),       # m04 noter, décider, adapter son offre
 ], ["la veille", "scroller", "question précise", "sources fiables", "l'IA", "études de marché", "30 minutes",
     "créneau fixe", "carnet de bord", "adaptez votre offre"],
 schemas=[{"type": "checks", "morceau": 0, "at": 644.55, "dur": 2.0, "titre": "LA VEILLE PRO",
           "lignes": [["Scroller sur Insta ou TikTok", False]], "temps": [644.7], "verdicts": [645.6]},
          {"type": "timeline", "morceau": 1, "at": 647.8, "dur": 12.5, "titre": "LA MÉTHODE",
           "etapes": [{"icone": "cible", "titre": "Une question précise", "texte": "obligations, sport santé, tarifs locaux"},
                      {"icone": "livre", "titre": "3 à 5 sources fiables", "texte": "officielle, info, marché"}],
           "temps": [648.4, 654.7]},
          {"type": "flow", "morceau": 4, "at": 676.0, "dur": 10.3, "etapes": [["Noter"], ["Décider"], ["Adapter son offre"]],
           "temps": [676.1, 680.1, 683.6]}])

# P4 — le CQP te met en règle, mais tes cours doivent plaire.
reel("reel-parcours-cours-vivants", "En règle et des cours qui plaisent", [
  M("b", 938.6, 943.35, "serre", [941.3]),       # m00 hook : certifiée mais cours chiants
  M("wb", 944.9, 947.55, "large"),                # m01 tu mets pas le feu dans tes cours
  M("b", 887.0, 889.2, "serre"),                  # m02 on regarde la satisfaction client en premier
  M("b", 889.7, 893.8, "large", [892.0]),        # m03 la sécurité, la loi : c'est le CQP
  M("b", 949.9, 957.55, "serre", [953.0]),       # m04 selon le public : faut que ça bouge
  M("wb", 963.3, 965.45, "serre"),                # m05 ton studio, faut qu'il tourne
  M("b", 966.7, 972.75, "serre"),                 # m06 te protéger (loi, sécurité) sinon tu fermes
  M("b", 973.3, 976.95, "large", [975.3]),       # m07 et il faut que tu vives : un studio rempli
 ], ["hyper chiant", "s'amusent pas", "le feu", "satisfaction client", "c'est le CQP", "ça bouge", "ça pète",
     "tourner ton studio", "tu fermes la boutique", "rempli"],
 broll=[{"src": SG, "de": 21.0, "vf": crop(.5), "morceau": 4, "at": 955.6, "dur": 1.8}],   # « faut que ça bouge, que ça pète »
 schemas=[{"type": "vs", "morceau": 6, "at": 966.8, "dur": 6.0, "titre": "LES DEUX COMPTENT",
           "gauche": {"icone": "bouclier", "titre": "En règle", "lignes": ["loi, sécurité"]},
           "droite": {"icone": "feu", "titre": "Plein", "lignes": ["cours vivants"]}, "temps": [967.3, 971.0]}])

# P5 — quand tu t'engages, tu le fais à fond.
reel("reel-parcours-a-fond", "Tu le fais à fond", [
  M("b", 1117.3, 1121.65, "serre", [1119.6]),    # m00 hook
  M("wb", 1099.6, 1107.82, "large", [1104.3]),    # m01 cardio boxing, circuit training : ça m'éclatait
  M("b", 1114.5, 1115.35, "serre"),               # m02 j'ai jamais rechigné
  M("wb", 1138.1, 1149.35, "serre", [1142.0]),   # m03 le patron te demande de dépanner un cours de 20
  M("b", 1153.4, 1162.4, "serre", [1157.8]),    # m04 s'engager : ça fait partie du boulot
 ], ["à fond", "cardio boxing", "circuit training", "m'éclatait", "jamais rechigné", "dépannes", "s'engager",
     "partie du boulot"],
 broll=[{"src": SG, "de": 24.0, "vf": crop(.45), "morceau": 1, "at": 1100.0, "dur": 1.6},   # « cardio boxing »
        {"src": SG, "de": 9.0, "vf": crop(.5), "morceau": 1, "at": 1103.1, "dur": 1.5}])     # « circuit training »
