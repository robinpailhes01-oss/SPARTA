"""Plans des reels tirés de l'intervention « Mindset » de Lucas (Sparta Académie).
Deux cadres de la même vidéo 4K : « t » = Lucas en plan serré (recadrage natif 1080 × 1920, tête à ~25 % du haut),
« w » = la salle de cours entière (contexte : il parle à ses élèves). Sans musique, appel Académie à la fin."""
import json
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
SRC = "rushes/interventions/mindset.mov"
BASE = {
 "fps": 30, "modele": "large-v3",
 "prises": {"t": SRC, "w": SRC},
 "vf": {"t": "crop=1080:1920:720:500," + TM, "w": "scale=1080:1920:flags=lanczos," + TM},
 "cadres": {"t": {"L": {"origin": "50% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
            "w": {"L": {"origin": "62% 27%", "tight_scale": 1.6, "wide_scale": 1.0}}},
}
AC, SG = "rushes/coaching/action1.mp4", "rushes/coaching/smallgroup.mp4"
def crop(cx): return f"crop=608:1080:{int(min(max(cx * 1920 - 304, 0), 1312))}:0,"
EDL = {"cap_style": "epure", "cap_max_chars": 26, "sch_plein": True,
       "end_card": {"logo": "assets/brand/logo_or_blanc.png", "dur": 2.4, "cta": "DEMANDE LE **PROGRAMME**"}}
def M(p, a, b, cad, flips=None): 
    d = {"prise": p, "in": a, "out": b, "qui": "L", "cadrage": cad}
    if flips: d["flips"] = flips
    return d

# R1 — « T'es interchangeable » : l'info est partout, ce qui fait payer c'est l'accompagnement.
r1 = {**BASE, "title": "T'es interchangeable — Sparta Académie",
 "morceaux": [
  M("t", 922.9, 929.45, "serre", [926.75]),     # m00 hook : le plan, les séries, les reps… t'es interchangeable
  M("w", 937.5, 938.8, "large"),                 # m01 les gens savent qu'il faut manger des légumes (il parle à la classe)
  M("w", 944.3, 945.95, "serre"),                # m02 tu peux le trouver sur Internet
  M("t", 953.4, 956.95, "serre"),                # m03 la manière d'être accompagné… c'est ça la différence
  M("w", 1091.9, 1098.85, "large", [1095.0]),   # m04 des gens qui respectent le plan ne paient pas un coach
  M("t", 1105.4, 1110.6, "serre", [1109.1]),    # m05 s'ils nous paient… on n'a pas inventé la poudre
  M("t", 1080.25, 1090.3, "serre", [1086.5]),   # m06 le coach avec une boîte à outils… toute la différence
 ],
 "broll": [
  {"src": AC, "de": 24.0, "vf": crop(.6), "morceau": 5, "at": 1106.45, "dur": 1.5},   # « un truc qu'ils n'arrivent pas à faire » : coach qui aide au squat
  {"src": SG, "de": 12.0, "vf": crop(.5), "morceau": 6, "at": 1086.6, "dur": 1.8},    # « faire passer à l'action ses clients »
 ],
 "schemas": [
  {"type": "vs", "morceau": 3, "at": 953.5, "dur": 3.4, "titre": "CE QU'ON VIENT CHERCHER",
   "gauche": {"icone": "livre", "titre": "L'info", "lignes": ["dispo partout"]},
   "droite": {"icone": "perso", "titre": "Le coach", "lignes": ["qui accompagne"]},
   "accent": "d", "temps": [953.6, 954.0]},
 ],
 "edl": {**EDL, "keywords": ["interchangeable", "légumes", "Internet", "accompagné", "la différence",
                             "inventé la poudre", "boîte à outils", "passer à l'action", "toute la différence"]}}

# R3 — « C'est le coach » : même méthode pour tous, résultats différents.
r3 = {**BASE, "title": "C'est le coach — Sparta Académie",
 "morceaux": [
  M("t", 1349.7, 1352.95, "serre", [1352.3]),   # m00 hook : comment tu augmentes le respect de la méthode ? C'est le coach.
  M("w", 1333.5, 1335.3, "large"),               # m01 la méthode Sparta est la même pour tous les coachs
  M("t", 1335.9, 1338.45, "serre"),              # m02 comment ça se fait que des coachs fassent perdre du poids
  M("w", 1340.0, 1343.1, "large", [1341.9]),    # m03 avec le même profil ? d'autres n'y arrivent pas
  M("t", 1345.8, 1349.15, "serre", [1347.3]),   # m04 pas qu'une question de méthode : de respect de la méthode
  M("w", 1354.25, 1357.85, "serre"),             # m05 c'est le coach qui bloque
  M("t", 1359.4, 1364.95, "serre", [1363.4]),   # m06 il n'arrive pas à faire monter l'engagement
  M("t", 1368.5, 1369.95, "large"),              # m07 il perd les gens
  M("t", 1371.45, 1373.3, "serre"),              # m08 il n'arrive pas à taper dans l'émotion
  M("t", 1378.7, 1382.85, "large"),              # m09 la boîte à outils, le tact
  M("w", 1383.3, 1385.9, "serre"),               # m10 tact, communication, la forme
 ],
 "broll": [
  {"src": AC, "de": 13.0, "vf": crop(.5), "morceau": 1, "at": 1334.0, "dur": 1.2},    # « la méthode Sparta »
  {"src": SG, "de": 18.0, "vf": crop(.45), "morceau": 10, "at": 1384.1, "dur": 1.6},  # « de la communication »
 ],
 "schemas": [
  {"type": "icones", "morceau": 9, "at": 1378.8, "dur": 4.0, "titre": "CE QUI ACTIVE UN CLIENT",
   "items": [{"icone": "coeur", "texte": "L'émotion"}, {"icone": "livre", "texte": "La boîte à outils"},
             {"icone": "bulle", "texte": "Le tact"}], "colonnes": 3, "temps": [1378.9, 1380.0, 1381.4]},
 ],
 "edl": {**EDL, "keywords": ["C'est le coach", "méthode Sparta", "la même", "même profil", "respect de la méthode",
                             "engagement", "perd les gens", "l'émotion", "boîte à outils", "tact", "communication"]}}

for nom, p in (("reel-mindset-interchangeable", r1), ("reel-mindset-cest-le-coach", r3)):
    import os; os.makedirs(f"videos/{nom}", exist_ok=True)
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
    print(nom, round(sum(m["out"] - m["in"] for m in p["morceaux"]), 1), "s de parole")

# R4 — « Ne lui dis pas, fais-le-lui dire » : poser des questions plutôt que juger (Lucas un peu plus à droite → recadrage x 900).
r4 = {**BASE, "title": "Ne lui dis pas, fais-le-lui dire — Sparta Académie",
 "vf": {"t": "crop=1080:1920:900:500," + TM, "w": BASE["vf"]["w"]},
 "cadres": {"t": BASE["cadres"]["t"], "w": {"L": {"origin": "68% 27%", "tight_scale": 1.6, "wide_scale": 1.0}}},
 "morceaux": [
  M("t", 209.4, 210.75, "serre"),                # m00 hook : en tant que coach, on fait souvent cette erreur
  M("w", 215.75, 217.75, "large", [216.7]),     # m01 tu sais bien qu'elle vient pour perdre du poids, non ?
  M("t", 219.95, 223.4, "serre", [222.45]),     # m02 mais tu vas pas lui dire… elle va mal le prendre
  M("w", 225.95, 230.05, "serre"),               # m03 ça fait jugement… donc : quels sont vos objectifs ?
  M("t", 232.2, 237.6, "large", [234.5]),       # m04 la prise de poids, c'est peut-être un choc émotionnel
  M("t", 240.7, 246.1, "serre"),                 # m05 une rupture, un décès… TCA, éducation
  M("w", 270.3, 274.7, "large", [271.8]),       # m06 tu peux pas lui dire : pose des questions
  M("t", 309.45, 312.95, "serre", [311.9]),     # m07 s'il le sort par lui-même, il va le conscientiser
  M("w", 313.95, 316.6, "serre"),                # m08 en coaching comme en bilan, c'est la même chose
 ],
 "broll": [
  {"src": AC, "de": 28.0, "vf": crop(.55), "morceau": 8, "at": 314.9, "dur": 1.6},   # « en bilan » : coach à l'écoute de sa cliente
 ],
 "schemas": [
  {"type": "icones", "morceau": 5, "at": 240.75, "dur": 5.2, "titre": "CE QUI SE CACHE DERRIÈRE",
   "items": [{"icone": "coeur", "texte": "Un choc émotionnel"}, {"icone": "perso", "texte": "Une rupture, un deuil"},
             {"icone": "assiette", "texte": "Des troubles alimentaires"}, {"icone": "livre", "texte": "L'éducation"}],
   "colonnes": 2},
 ],
 "edl": {**EDL, "keywords": ["cette erreur", "perdre du poids", "mal le prendre", "jugement", "objectifs",
                             "choc émotionnel", "poser des questions", "conscientiser", "la même chose"]}}
json.dump(r4, open("videos/reel-mindset-poser-des-questions/plan.json", "w") if os.makedirs("videos/reel-mindset-poser-des-questions", exist_ok=True) is None else None, ensure_ascii=False, indent=1)

# Corrections de transcription (même nombre de mots) et coupe allongée pour garder « l'émotion ».
r1["morceaux"][6]["texte"] = ("Le coach qui arrive à avoir une boîte à outils étoffée pour arriver à péter ses blocages, il va arriver "
                              "à faire passer à l'action à ses clients. Et là, il va faire toute la différence.")
r3["morceaux"][1]["texte"] = "La méthode Sparta est la même pour tous les coachs."
r3["morceaux"][3]["texte"] = "Avec le même profil ? D'autres coachs n'y arrivent pas."
r3["morceaux"][7]["texte"] = "Il perd les gens, ils ne sont plus activés."
r3["morceaux"][8]["out"] = 1373.75
r3["morceaux"][8]["texte"] = "Parce qu'il n'arrive pas à taper dans l'émotion."
for nom, p in (("reel-mindset-interchangeable", r1), ("reel-mindset-cest-le-coach", r3), ("reel-mindset-poser-des-questions", r4)):
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
r4["morceaux"][1]["texte"] = "Tu sais bien qu'elle vient pour perdre du poids, non ?"
json.dump(r4, open("videos/reel-mindset-poser-des-questions/plan.json", "w"), ensure_ascii=False, indent=1)
