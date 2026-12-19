"""Reels tirés de l'« Intervention décembre » de Lucas (Sparta Académie, 67 min, 4K HDR, plan large fixe).
Lucas bouge : prise « d » = recadrage à droite (là où il est presque tout le temps), « c » = centre-gauche,
« g » = gauche, « w » = plan entier (quand il traverse). Les élèves sont hors du recadrage.
Sans musique. Appel Académie, sauf « la salle seule » (appel Coaching)."""
import json, os
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
SRC = "rushes/interventions/decembre.mov"
BASE = {"fps": 30, "modele": "large-v3", "prises": {"d": SRC, "c": SRC, "g": SRC, "w": SRC},
        "vf": {"d": "crop=1080:1920:1080:600," + TM, "c": "crop=1080:1920:270:600," + TM,
               "g": "crop=1080:1920:0:600," + TM, "w": "scale=1080:1920:flags=lanczos," + TM},
        "cadres": {"d": {"L": {"origin": "55% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "c": {"L": {"origin": "45% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "g": {"L": {"origin": "55% 27%", "tight_scale": 1.3, "wide_scale": 1.0}},
                   "w": {"L": {"origin": "50% 30%", "tight_scale": 1.0, "wide_scale": 1.0}}}}
OFF = {"d": 0, "c": 1000, "g": 2000, "w": 3000}
SG = "rushes/coaching/smallgroup.mp4"; A1 = "rushes/coaching/action1.mp4"
def crop(cx): return f"crop=608:1080:{int(min(max(cx * 1920 - 304, 0), 1312))}:0,"
ACA = "DEMANDE LE **PROGRAMME**"; COA = "RÉSERVEZ VOTRE **BILAN FORME OFFERT**"
def M(p, a, b, cad, flips=None, texte=None):
    d = {"prise": p, "in": a, "out": b, "qui": "L", "cadrage": cad}
    if flips: d["flips"] = flips
    if texte: d["texte"] = texte
    return d
def reel(nom, titre, morceaux, keywords, broll=(), schemas=(), cta=ACA, marque="Sparta Académie"):
    plages = sorted((m["in"] + OFF[m["prise"]], m["out"] + OFF[m["prise"]]) for m in morceaux)
    assert all(a[1] <= b[0] for a, b in zip(plages, plages[1:])), nom + " : morceaux qui se chevauchent sur la timeline"
    sch = []
    for s in schemas:
        o = OFF[morceaux[s["morceau"]]["prise"]]; s = dict(s)
        for k in ("temps", "verdicts"):
            if k in s: s[k] = [round(x + o, 3) for x in s[k]]
        sch.append(s)
    p = {**BASE, "title": f"{titre} — {marque}", "morceaux": morceaux, "broll": list(broll), "schemas": sch,
         "edl": {"cap_style": "epure", "cap_max_chars": 26, "sch_plein": True, "keywords": keywords,
                 "end_card": {"logo": "assets/brand/logo_or_blanc.png", "dur": 2.4, "cta": cta}}}
    os.makedirs(f"videos/{nom}", exist_ok=True)
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
    print(nom, round(sum(m["out"] - m["in"] for m in morceaux), 1), "s de parole")

# D1 — le diplôme te donne le droit d'exercer, pas des clients.
reel("reel-dec-diplome", "Le diplôme ne te donnera pas de clients", [
  M("g", 43.68, 46.70, "serre"),                     # m00 hook
  M("d", 50.02, 55.66, "large", [52.9]),             # m01 combien vivront du métier dans 3 ans ?
  M("d", 92.18, 95.1, "serre"),                      # m02 pas de relation diplôme / ce que tu gagnes
  M("w", 117.42, 123.22, "large"),                   # m03 droit d'exercer : CQP, certification Pilates
  M("c", 123.68, 126.64, "serre"),                   # m04 se spécialiser = une expertise qui différencie
  M("c", 161.48, 165.18, "large"),                   # m05 pour vivre du métier : attirer, signer, transformer, fidéliser
 ], ["droit d'exercer", "des clients", "vivront encore", "trois ans", "aucune relation", "CQP", "certification",
     "se spécialiser", "vous différencie", "vivre du métier", "attirer", "fidéliser"],
 schemas=[{"type": "checks", "morceau": 0, "at": 43.7, "dur": 3.0, "titre": "LE DIPLÔME TE DONNE",   # Lucas est de dos
           "lignes": [["Le droit d'exercer", True], ["Des clients", False]], "temps": [44.2, 45.4], "verdicts": [44.8, 46.3]},
          {"type": "flow", "morceau": 5, "at": 161.5, "dur": 4.2, "titre": "POUR VIVRE DU MÉTIER",
           "etapes": [["Attirer"], ["Signer"], ["Transformer"], ["Fidéliser"]], "temps": [163.6, 164.0, 164.4, 164.8]}])

# D6 — mêmes outils, mêmes programmes : c'est l'énergie du coach qui remplit le planning.
reel("reel-dec-energie", "C'est toi qu'ils viennent voir", [
  M("d", 1351.36, 1353.92, "serre"),                 # m00 hook : c'est vous qui faites la différence
  M("d", 1356.46, 1365.54, "large", [1360.5]),       # m01 les profs ne tournent pas pareil, mêmes outils
  M("d", 1368.24, 1374.34, "serre", [1371.6]),       # m02 des coachs pleins à craquer
  M("d", 1382.38, 1386.28, "serre"),                 # m03 même protocole, mêmes machines (carte)
  M("d", 1387.46, 1393.94, "large"),                 # m04 c'est énergétique : ils viennent pour la personne
  M("d", 1419.22, 1423.92, "serre"),                 # m05 continuer de te former, prendre confiance
  M("d", 1430.57, 1432.89, "large"),                 # m06 ils viennent pour toi et ton énergie
 ], ["la différence", "votre énergie", "pas pareil", "mêmes outils", "mêmes programmes", "l'énergie du coach",
     "pleins à craquer", "énergétique", "cette personne", "te former", "confiance", "ton énergie"],
 schemas=[{"type": "checks", "morceau": 3, "at": 1382.4, "dur": 3.9, "titre": "TOUT EST PAREIL",
           "lignes": [["Même protocole", True], ["Mêmes applis", True], ["Même cadre", True], ["Mêmes machines", True]],
           "temps": [1382.6, 1383.3, 1384.7, 1385.3], "verdicts": [1382.9, 1383.6, 1385.0, 1385.6]}])

# D7 — la salle seule, l'appli seule, le régime seul : ça ne marche pas sans être guidé (appel Coaching).
reel("reel-dec-salle-seule", "Seul, ça ne marche pas", [
  M("d", 1490.77, 1493.55, "serre"),                 # m00 hook : perdre du poids = aller en salle ?
  M("d", 1495.40, 1496.19, "large"),                 # m01 ça ne fonctionne pas
  M("d", 1498.97, 1501.47, "serre"),                 # m02 la salle marche pour des mecs comme moi
  M("d", 1502.99, 1513.55, "large", [1509.2]),       # m03 qui ont déjà appris, coachés 3, 6 mois, 1 an
  M("d", 1514.47, 1515.97, "serre"),                 # m04 pour tout le reste, ça ne marche pas
  M("d", 1525.99, 1534.23, "large"),                 # m05 applis, régimes : il faut être structuré, accompagné
 ], ["perdre du poids", "salle de sport", "ne fonctionne pas", "déjà appris", "des coachs", "disciplinés",
     "ne marche pas", "structuré", "accompagné", "qui te guide"],
 broll=[{"src": SG, "de": 12.0, "vf": crop(.5), "morceau": 3, "at": 1507.4, "dur": 1.6}],   # « ils ont pris des coachs »
 schemas=[{"type": "checks", "morceau": 5, "at": 1526.0, "dur": 6.5, "titre": "SEUL, ÇA NE MARCHE PAS",
           "lignes": [["La salle", False], ["Les applis", False], ["Les régimes", False], ["Être guidé", True]],
           "temps": [1526.2, 1526.9, 1527.5, 1530.3], "verdicts": [1528.7, 1528.8, 1528.9, 1532.0]}],
 cta=COA, marque="Sparta Coaching")

# D9 — l'IA ne remplacera jamais une présence humaine : le coaching privé a de l'avenir.
reel("reel-dec-ia", "L'IA ne remplacera jamais un coach", [
  M("d", 2166.36, 2169.36, "serre"),                 # m00 hook
  M("d", 2169.48, 2171.32, "large"),                 # m01 accompagnement, écoute
  M("d", 2178.60, 2186.80, "serre", [2183.1]),       # m02 dans 15 ans, toujours des entrepreneurs
  M("d", 2186.94, 2192.48, "large"),                 # m03 une structure physique, c'est plus sûr
  M("d", 2398.43, 2400.35, "serre"),                 # m04 qu'est-ce qui te rend irremplaçable ?
 ], ["métier d'avenir", "l'IA", "présence humaine", "accompagnement", "l'écoute", "15 ans", "décompresser",
     "coaching privé", "plus sûr", "irremplaçable"],
 broll=[{"src": A1, "de": 28.0, "vf": crop(.5), "morceau": 2, "at": 2181.1, "dur": 1.8}])   # « viennent en coaching privé »

# D13 — trop de technique, pas assez de clients.
reel("reel-dec-technique", "Le meilleur coach du monde, sans clients", [
  M("d", 2777.32, 2783.26, "serre", [2780.4]),       # m00 hook
  M("d", 2804.90, 2808.48, "large"),                 # m01 après le CQP, du mal à avoir des résultats
  M("d", 2811.32, 2815.98, "serre"),                 # m02 trop sur la technique
  M("d", 2816.52, 2820.90, "large"),                 # m03 pas assez sur les 4 leviers (carte)
  M("d", 2821.22, 2825.00, "large"),                 # m04 des coachs qui cartonnent sans soulevé de terre
  M("d", 2828.46, 2830.18, "serre"),                 # m05 soulevé de terre parfait, mais pas d'argent
 ], ["meilleur coach du monde", "sans clients", "pas de résultats", "ta passion", "CQP", "la technique",
     "quatre leviers", "développement d'activité", "cartonnent", "soulevé de terre", "parfait"],
 broll=[{"src": A1, "de": 24.0, "vf": crop(.5), "morceau": 2, "at": 2812.2, "dur": 1.5}],   # « la technique »
 schemas=[{"type": "flow", "morceau": 3, "at": 2816.6, "dur": 4.3, "titre": "LES 4 LEVIERS",
           "etapes": [["Attirer"], ["Convertir"], ["Satisfaire"], ["Fidéliser"]], "temps": [2817.2, 2817.9, 2818.6, 2819.3]}])

# D15 — avoir l'air de cartonner sur les réseaux ≠ bien vivre.
reel("reel-dec-reseaux", "Avoir l'air de cartonner", [
  M("d", 3146.47, 3151.30, "serre"),                 # m00 hook
  M("d", 3139.65, 3146.11, "large"),                 # m01 l'illusion d'avoir l'air en forme
  M("d", 3208.11, 3216.87, "serre"),                 # m02 20 000 followers, compte vide (carte)
  M("d", 3234.41, 3239.35, "large"),                 # m03 un business solide se construit dans l'ombre
  M("d", 3245.49, 3249.15, "serre"),                 # m04 un an de fondations solides
  M("d", 3250.79, 3255.85, "large"),                 # m05 les tempêtes : décembre, août, juillet
 ], ["cartonner", "les réseaux", "fin du mois", "l'illusion", "en forme", "apparences", "followers", "vide",
     "business solide", "dans l'ombre", "un an", "fondation solide", "tempête"],
 schemas=[{"type": "vs", "morceau": 2, "at": 3211.6, "dur": 5.2, "titre": "ATTENTION AUX APPARENCES",
           "gauche": {"icone": "bulle", "titre": "Ce qu'on voit", "lignes": ["20 000 abonnés"]},
           "droite": {"icone": "euro", "titre": "La réalité", "lignes": ["compte vide"]}, "temps": [3212.4, 3215.3]}])

# D8 — le coaching en ligne lui a fait perdre le sens ; il revient au coaching en vrai.
reel("reel-dec-sens", "J'ai perdu le sens", [
  M("d", 1856.02, 1857.94, "large"),                 # m00 hook : coaching en ligne pendant le Covid
  M("d", 1862.98, 1863.80, "serre"),                 # m01 j'ai perdu du sens
  M("d", 1871.68, 1876.34, "large"),                 # m02 tunnels, webconférences, e-books (carte)
  M("d", 1879.08, 1880.86, "serre"),                 # m03 des leads de partout
  M("d", 1888.84, 1891.36, "large"),                 # m04 des sous, mais plus aligné
  M("d", 1891.96, 1892.80, "serre"),                 # m05 plus le temps de rien
  M("d", 1894.18, 1897.44, "large"),                 # m06 plus de vie, derrière l'ordinateur
  M("d", 1920.88, 1926.50, "serre", [1923.4]),       # m07 je coache pour le contact humain
  M("d", 1929.54, 1932.24, "large"),                 # m08 mieux dans ma peau quand je coache
 ], ["coaching en ligne", "perdu du sens", "tunnels de vente", "leads", "aligné", "plus de vie", "ordinateur",
     "contact humain", "l'échange", "mieux dans ma peau"],
 schemas=[{"type": "flow", "morceau": 2, "at": 1871.7, "dur": 4.6, "titre": "J'AVAIS TOUT MIS EN PLACE",
           "etapes": [["Tunnels de vente"], ["Webconférences"], ["E-books gratuits"]], "temps": [1872.7, 1873.6, 1874.8]}])

# D14 — la fidélisation, c'est d'abord la satisfaction (les cadeaux n'y changent rien).
reel("reel-dec-satisfaire", "La base, c'est satisfaire", [
  M("d", 2878.56, 2879.90, "serre"),                 # m00 hook
  M("d", 2845.96, 2849.20, "large"),                 # m01 satisfais / fidéliseras (carte)
  M("d", 2850.92, 2851.76, "serre"),                 # m02 même si tu mets des actions
  M("d", 2854.66, 2860.78, "large", [2858.7]),       # m03 bon cadeau, partenaire : s'il n'est pas satisfait…
  M("d", 2870.40, 2875.66, "serre"),                 # m04 sans résultat, pas de recommandation
  M("d", 2880.26, 2889.40, "large", [2884.2]),       # m05 satisfait : recommande-moi, ils viendront
 ], ["satisfaire", "satisfais", "fidéliseras", "bon cadeau", "pas satisfait", "résultat", "recommander",
     "recommande-moi", "ils vont venir"],
 schemas=[{"type": "vs", "morceau": 1, "at": 2846.0, "dur": 3.2, "titre": "LA RÈGLE",
           "gauche": {"icone": "croix", "titre": "Pas satisfait", "lignes": ["il part"]},
           "droite": {"icone": "coche", "titre": "Satisfait", "lignes": ["il reste"]}, "temps": [2846.2, 2847.9]}])
