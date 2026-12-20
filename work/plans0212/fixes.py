"""Corrections après le premier assemblage : sous-titres (même nombre de mots que la transcription, élisions
comptées comme un mot) et deux coupes à reprendre (Julien : « Une chose » coupé, « chacun » coupé ;
Franck : on s'arrête avant « donc c'était super chouette »)."""
import json
FIX = {("temoignage-naila", 3): "_ Le Pilates, je pratiquais déjà.",
       ("temoignage-naila", 4): "je ne connaissais pas tout ce qui était biomécanique, _ le rapport avec le corps, etc. Et donc du coup, le fait d'en apprendre plus aussi sur la musculation.",
       ("temoignage-naila", 6): "Ils nous suivent vachement sur ce qu'on veut faire.",
       ("temoignage-naila", 8): "très dans la discussion, pas nécessairement comme des cours magistraux.",
       ("temoignage-juliette", 3): "J'ai choisi Sparta Academy parce qu'on est formé par des professionnels, donc des coachs qui ont de l'expérience.",
       ("temoignage-juliette", 7): "On est très bien encadrés par les formateurs.",
       ("temoignage-juliette", 11): "Ça m'a vraiment lancée.",
       ("temoignage-mahe", 1): "Je m'appelle Mahé, j'ai 25 ans.",
       ("temoignage-mahe", 7): "Sparta m'a apporté _",
       ("reel-aca-nutrition", 7): "Du coup, chez Sparta, on l'apprend de connaître les macros, les protéines, les lipides, les glucides.",
       ("temoignage-franck", 2): "J'ai choisi de faire une reconversion _ professionnelle. J'ai été tatoueur.",
       ("temoignage-franck", 6): "Profs vraiment terribles qui savent de quoi ils parlent.",
       ("temoignage-franck", 7): "Il y a le côté sportif, il y a le côté diète, _ l'anato, la physio, mais il y a aussi le côté business.",
       ("temoignage-franck", 11): "Ne doute plus, fonce et viens chez Sparta!"}
COUPES = {("temoignage-julien-cqp", 0): {"out": 136.78}, ("temoignage-julien-cqp", 1): {"in": 136.88},
          ("temoignage-julien-cqp", 8): {"out": 156.35}, ("temoignage-franck", 10): {"out": 47.42}}
for (nom, i), t in FIX.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f)); p["morceaux"][i]["texte"] = t
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print(nom, i, "texte ok")
for (nom, i), c in COUPES.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f)); p["morceaux"][i].update(c)
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print(nom, i, c)
# Julien m01 : « Une » à peine prononcé, la transcription fine ne le garde pas.
f = "videos/temoignage-julien-cqp/plan.json"; p = json.load(open(f))
p["morceaux"][1]["texte"] = "Une chose que je savais pas faire, après, c'était de pouvoir programmer par rapport aux objectifs des uns et des autres."
json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print("julien m01 texte ok")
# Mahé m08 : « de la confiance » commence plus tôt que prévu (267,4 s).
f = "videos/temoignage-mahe/plan.json"; p = json.load(open(f)); p["morceaux"][8]["in"] = 267.30
json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print("mahe m08 ok")
