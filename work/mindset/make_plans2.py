"""Lot 2 des reels « Mindset » (Sparta Académie) : 5 passages de plus. Même méthode que make_plans.py :
« t » = Lucas en plan serré (recadrage natif 4K, centré sur x 1400), « w » = la salle entière. Sans musique."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
SRC = "rushes/interventions/mindset.mov"
BASE = {"fps": 30, "modele": "large-v3", "prises": {"t": SRC, "w": SRC},
        "vf": {"t": "crop=1080:1920:860:500," + TM, "w": "scale=1080:1920:flags=lanczos," + TM},
        "cadres": {"t": {"L": {"origin": "50% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "w": {"L": {"origin": "66% 27%", "tight_scale": 1.6, "wide_scale": 1.0}}}}
OFF = {"t": 0, "w": 1000}
AC, SG = "rushes/coaching/action1.mp4", "rushes/coaching/smallgroup.mp4"
def crop(cx): return f"crop=608:1080:{int(min(max(cx * 1920 - 304, 0), 1312))}:0,"
EDL = {"cap_style": "epure", "cap_max_chars": 26, "sch_plein": True,
       "end_card": {"logo": "assets/brand/logo_or_blanc.png", "dur": 2.4, "cta": "DEMANDE LE **PROGRAMME**"}}
def M(p, a, b, cad, flips=None, texte=None):
    d = {"prise": p, "in": a, "out": b, "qui": "L", "cadrage": cad}
    if flips: d["flips"] = flips
    if texte: d["texte"] = texte
    return d
def reel(nom, titre, morceaux, keywords, broll=(), schemas=()):
    sch = []
    for s in schemas:                       # instants des schémas en temps brut → timeline (prise « w » décalée de 1000 s)
        o = OFF[morceaux[s["morceau"]]["prise"]]; s = dict(s)
        if "temps" in s: s["temps"] = [round(x + o, 3) for x in s["temps"]]
        sch.append(s)
    p = {**BASE, "title": titre + " — Sparta Académie", "morceaux": morceaux, "broll": list(broll), "schemas": sch,
         "edl": {**EDL, "keywords": keywords}}
    os.makedirs(f"videos/{nom}", exist_ok=True)
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
    print(nom, round(sum(m["out"] - m["in"] for m in morceaux), 1), "s de parole")

# R5 — la peur : le cerveau se fait des films, le pire n'arrive presque jamais.
reel("reel-mindset-le-pire", "On imagine toujours le pire", [
  M("t", 129.6, 131.95, "serre", [131.0]),      # m00 hook : on est toujours en train d'imaginer le pire
  M("w", 107.6, 109.6, "large"),                 # m01 le cerveau se fait des films
  M("t", 109.6, 116.4, "serre", [112.4]),       # m02 la veille d'une échéance : 50 000 scénarios, insomnies
  M("t", 116.6, 121.3, "large"),                 # m03 à l'arrivée, même pas un dixième
  M("w", 133.2, 136.4, "serre"),                 # m04 combien de fois le pire s'est passé ?
  M("t", 94.5, 99.5, "serre", [97.8]),          # m05 le trac sur scène : il part jamais, il s'atténue
  M("t", 100.3, 102.95, "large"),                # m06 tu banalises, elle devient normale
  M("w", 104.5, 107.5, "serre"),                 # m07 t'as moins peur de l'inconnu
 ], ["le pire", "des films", "50 000 scénarios", "insomnies", "un dixième", "le trac", "s'atténue", "normale", "l'inconnu"],
 schemas=[{"type": "vs", "morceau": 3, "at": 116.7, "dur": 4.5, "titre": "TA TÊTE VS LA RÉALITÉ",
           "gauche": {"icone": "attention", "titre": "Imaginé", "lignes": ["50 000 scénarios"]},
           "droite": {"icone": "coche", "titre": "Vécu", "lignes": ["même pas 1/10"]}, "accent": "d", "temps": [116.8, 117.8]}])

# R7 — marché saturé ? Non : l'attitude et le temps.
reel("reel-mindset-autoroute", "Marché saturé ? Non", [
  M("t", 728.35, 732.25, "serre", [730.4]),     # m00 hook : c'est saturé ? Non. Pour ceux qui sont bons, une autoroute
  M("w", 678.5, 682.4, "large", [680.9]),       # m01 quelqu'un qui ne lâche rien… il bouffera les autres
  M("t", 682.6, 683.7, "serre"),                 # m02 un marathon, pas un sprint
  M("t", 684.4, 688.4, "large", [687.5]),       # m03 la première année ils te passent devant : fais confiance au temps
  M("w", 688.6, 691.95, "serre"),                # m04 l'attitude : tu tombes, tu te relèves
  M("t", 719.3, 726.8, "serre"),                 # m05 6 mois / 1, 2, 3 ans / 3 ans d'avance
  M("t", 734.9, 738.8, "large", [737.6]),       # m06 pas saturé : les gens ont besoin de coachs
 ], ["saturé", "autoroute", "ne lâche rien", "marathon", "sprint", "confiance au temps", "l'attitude", "tu te relèves",
     "3 ans d'avance", "besoin de coachs"],
 schemas=[{"type": "timeline", "morceau": 5, "at": 719.4, "dur": 7.3, "titre": "CEUX QUI S'ACCROCHENT",
           "etapes": [{"icone": "horloge", "titre": "6 mois", "texte": "beaucoup s'arrêtent là"},
                      {"icone": "calendrier", "titre": "1, 2, 3 ans", "texte": "ceux qui tiennent"},
                      {"icone": "hausse", "titre": "3 ans d'avance", "texte": "sur les nouveaux"}],
           "temps": [719.6, 721.6, 725.5]}])

# R8 — « Arrête de parler, agis » : ça ne marche jamais, il faut trouver le blocage.
reel("reel-mindset-excuses", "Les excuses de tes clients", [
  M("t", 1049.3, 1051.95, "serre", [1050.8], "Arrête de parler, fais. Mais ce genre de phrase, ça ne marche jamais."),  # m00 hook
  M("w", 969.25, 973.45, "large", [971.3]),     # m01 ils ont toujours un truc, des excuses
  M("t", 979.5, 985.6, "serre", [982.5]),       # m02 ça sert à rien de les bannir : ils te paient pour trouver des solutions
  M("t", 1030.5, 1034.45, "serre"),              # m03 entre parler et agir, un point de blocage
  M("w", 1034.85, 1039.45, "serre"),             # m04 « arrête de parler, agis » : il ne peut pas
  M("t", 1041.9, 1045.9, "serre", [1043.4]),    # m05 trouver pourquoi il parle et n'agit pas
 ], ["ça ne marche jamais", "des excuses", "trouver des solutions", "point de blocage", "il ne peut pas", "n'agit pas"],
 broll=[{"src": SG, "de": 12.0, "vf": crop(.5), "morceau": 2, "at": 983.3, "dur": 1.9}],   # « trouver des solutions » : coach qui guide
 schemas=[{"type": "flow", "morceau": 3, "at": 1030.6, "dur": 3.9, "titre": "ENTRE LES DEUX",
           "etapes": [["Parler"], ["Point de blocage"], ["Agir"]], "temps": [1032.2, 1033.7, 1034.1]}])

# R9 — la limite du coaching : prendre ses responsabilités.
reel("reel-mindset-responsabilite", "La limite du coaching", [
  M("t", 332.45, 336.95, "serre", [335.8]),     # m00 hook : si tu mets pas d'actions en place, je ne peux plus rien pour toi
  M("w", 347.1, 349.5, "large"),                 # m01 le problème persiste… on n'en parle plus
  M("t", 349.9, 355.1, "serre"),                 # m02 soit tu changes, soit tu acceptes de rester
  M("t", 362.4, 370.4, "large", [365.0, 369.2]),# m03 si tu n'es pas prêt à péter le blocage, je suis limité
  M("w", 409.4, 413.0, "serre"),                 # m04 on ne transforme pas quelqu'un qui n'est pas prêt
  M("t", 413.8, 416.6, "serre"),                 # m05 conscientiser, être prêt, passer à l'action
 ], ["actions en place", "la limite", "passes pas à l'action", "la responsabilité", "point de blocage", "limité",
     "transformer", "conscientiser", "être prêt", "passer à l'action"],
 schemas=[{"type": "vs", "morceau": 2, "at": 350.0, "dur": 5.0, "titre": "TU PRENDS LA RESPONSABILITÉ",
           "gauche": {"icone": "hausse", "titre": "De changer", "lignes": ["tu agis"]},
           "droite": {"icone": "cadenas", "titre": "De rester", "lignes": ["tu l'acceptes"]}, "accent": "g",
           "temps": [350.2, 353.1]},
          {"type": "flow", "morceau": 5, "at": 413.85, "dur": 3.2, "etapes": [["Conscientiser"], ["Être prêt"], ["Passer à l'action"]],
           "temps": [414.6, 415.4, 416.0]}])

# R10 — le penseur et celui qui fait (le titre de son support : « The Thinker / The Doer »).
reel("reel-mindset-penseur", "Le penseur et celui qui fait", [
  M("t", 420.6, 429.65, "serre", [424.2, 427.0]),  # m00 hook : le penseur reste au stade de la pensée
  M("w", 429.85, 436.55, "large", [431.5]),        # m01 et j'en ai aussi, des blocages
  M("t", 446.4, 449.5, "serre"),                    # m02 c'est que j'ai un truc à travailler
  M("t", 450.0, 457.3, "large", [452.6]),          # m03 qu'est-ce qui me bloque ? procrastine ? remets au lendemain ?
 ], ["le penseur", "celui qui fait", "la pensée", "une peur", "croyance limitante", "j'en ai aussi", "un truc à travailler",
     "me bloque", "procrastine", "lendemain"],
 schemas=[{"type": "icones", "morceau": 3, "at": 450.05, "dur": 7.2, "titre": "LES QUESTIONS À SE POSER",
           "items": [{"icone": "cadenas", "texte": "Qu'est-ce qui me bloque ?"}, {"icone": "eclair", "texte": "Pourquoi je n'agis pas ?"},
                     {"icone": "horloge", "texte": "Pourquoi je procrastine ?"}, {"icone": "calendrier", "texte": "Pourquoi je remets à demain ?"}],
           "colonnes": 2, "temps": [450.2, 451.7, 453.0, 453.9]}])
