"""Reels tirés de l'intervention « polo beige » de Lucas (Sparta Académie, cours 03, 47 min, 4K HDR, plan large fixe).
Lucas est debout à droite, une élève de dos au premier plan : on recadre serré sur Lucas (810x1440 agrandi),
le haut du cadre s'arrête avant les élèves. Prise « r » = droite (début du cours), « m » = un peu plus au centre
(fin du cours), « c » = centre (quand il traverse). Sans musique. Appel Académie partout."""
import json, os
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
SRC = "rushes/interventions/polo.mov"
def cr(x): return f"crop=810:1440:{x}:640,scale=1080:1920:flags=lanczos," + TM
CAD = {"L": {"origin": "50% 30%", "tight_scale": 1.25, "wide_scale": 1.0}}
BASE = {"fps": 30, "modele": "large-v3", "prises": {"m": SRC, "r": SRC, "c": SRC},
        "vf": {"m": cr(975), "r": cr(1235), "c": cr(675)},
        "cadres": {"m": {"L": CAD["L"]}, "r": {"L": CAD["L"]}, "c": {"L": CAD["L"]}}}
OFF = {"m": 0, "r": 1000, "c": 2000}
SG = "rushes/coaching/smallgroup.mp4"; A1 = "rushes/coaching/action1.mp4"
def crop(cx): return f"crop=608:1080:{int(min(max(cx * 1920 - 304, 0), 1312))}:0,"
ACA = "DEMANDE LE **PROGRAMME**"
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

# PO1 — la vraie sécurité, c'est ta compétence (pas le CDI).
reel("reel-polo-securite", "Ta sécurité, c'est ta compétence", [
  M("r", 187.70, 190.12, "serre"),                   # m00 hook : ta sécurité, c'est ta propre compétence
  M("r", 184.75, 186.98, "large"),                   # m01 la sécurité, c'est des guillemets
  M("r", 193.00, 195.12, "serre"),                   # m02 ta valeur, ta compétence, c'est là ta sécurité
  M("r", 221.25, 223.98, "large"),                   # m03 le CDI, encore plus risqué
  M("r", 225.20, 227.62, "serre"),                   # m04 la boîte fait faillite, tu dégages avec
  M("r", 228.40, 231.10, "large"),                   # m05 pas sécuritaire, surtout de nos jours
 ], ["sécurité", "compétence", "guillemets", "ta valeur", "plus risqué", "faillite", "sécuritaire", "de nos jours"],
 schemas=[{"type": "vs", "morceau": 3, "at": 221.3, "dur": 2.7, "titre": "LA VRAIE SÉCURITÉ",
           "gauche": {"icone": "societe", "titre": "Un CDI", "lignes": ["dépend d'eux"]},
           "droite": {"icone": "bouclier", "titre": "Ta compétence", "lignes": ["reste à toi"]},
           "temps": [221.4, 222.6]}])

# PO2 — ne brûle pas les étapes : structure d'abord, et se former les 3 premières années.
reel("reel-polo-etapes", "Ne brûle pas les étapes", [
  M("r", 580.20, 581.50, "serre"),                   # m00 hook : il faut pas brûler les étapes
  M("r", 583.62, 586.55, "large"),                   # m01 au début, prendre les opportunités qu'on a
  M("r", 554.20, 560.62, "large"),                   # m02 ouvrir ton studio : d'abord travailler en structure
  M("r", 561.40, 566.92, "large"),                   # m03 année 1, année 2, année 3 (carte)
  M("r", 600.15, 601.30, "serre"),                   # m04 un temps d'acclimatation
  M("r", 605.15, 609.62, "large"),                   # m05 se former les trois premières années
  M("r", 610.30, 611.95, "serre"),                   # m06 vraiment, vraiment, vraiment se former
 ], ["brûler les étapes", "opportunités", "votre studio", "première étape", "structure", "l'expérience", "réseau",
     "se former", "acclimatation", "énorme", "trois premières années", "vraiment"],
 schemas=[{"type": "timeline", "morceau": 3, "at": 561.4, "dur": 5.5, "titre": "OBJECTIF INDÉPENDANT",
           "etapes": [{"icone": "contrat", "titre": "Année 1", "texte": "salarié + 1ers clients"},
                      {"icone": "equipe", "titre": "Année 2", "texte": "mixte"},
                      {"icone": "societe", "titre": "Année 3", "texte": "indépendant majoritaire"}],
           "temps": [562.3, 564.1, 565.3]}])

# PO3 — le syndrome de l'imposteur se soigne avec du terrain : coache, coache, coache.
reel("reel-polo-imposteur", "Comment tu sauras que tu es capable ?", [
  M("m", 2143.58, 2145.12, "serre"),                 # m00 hook : il faut que tu fasses, fasses, fasses
  M("m", 2119.45, 2123.42, "large"),                 # m01 aller chercher expérience et feedback
  M("m", 2124.05, 2132.60, "large"),                 # m02 à force qu'on te dise que c'est bien (carte)
  M("m", 2133.18, 2134.38, "serre"),                 # m03 récupérer de l'expérience
  M("m", 2137.30, 2138.22, "serre"),                 # m04 c'est la solution
  M("m", 2145.28, 2148.95, "large"),                 # m05 tu coaches les gens, individuel, collectif (b-roll)
  M("m", 2162.40, 2163.80, "serre"),                 # m06 et t'as pas le syndrome de l'imposteur
 ], ["fasses", "l'expérience", "feedback", "cette croyance", "c'est bien", "volume", "la solution",
     "tu coaches", "individuel", "collectif", "syndrome de l'imposteur"],
 broll=[{"src": SG, "de": 12.0, "vf": crop(.5), "morceau": 5, "at": 2145.4, "dur": 1.8}],
 schemas=[{"type": "flow", "morceau": 2, "at": 2124.1, "dur": 5.0, "titre": "TE SENTIR CAPABLE",
           "etapes": [["Pratiquer"], ["Du feedback"], ["Du volume"], ["Tu y crois"]],
           "temps": [2124.3, 2124.8, 2126.2, 2128.2]}])

# PO4 — si t'as peur, c'est bon : seule l'action enlève la peur.
reel("reel-polo-peur", "Si t'as peur, c'est bon", [
  M("m", 2293.30, 2296.90, "serre"),                 # m00 hook : si t'as peur c'est bon, ça te challenge
  M("m", 2277.38, 2281.00, "large"),                 # m01 lâche tes peurs, sois dans l'action
  M("m", 2282.52, 2286.24, "large"),                 # m02 il n'y a que l'action qui enlèvera ça (carte)
  M("m", 2287.15, 2289.15, "serre"),                 # m03 il faut que tu pratiques
  M("m", 2298.90, 2303.70, "large"),                 # m04 un stress un peu paralysant, mais c'est bon
  M("m", 2303.82, 2305.92, "serre"),                 # m05 avec la répétition
  M("m", 2307.28, 2309.00, "large"),                 # m06 on a tous été pourris au début
 ], ["t'as peur", "challenge", "tes peurs", "tes freins", "l'action", "bon sens", "pratiques", "paralysant",
     "c'est bon", "répétition", "au début"],
 schemas=[{"type": "vs", "morceau": 2, "at": 2282.55, "dur": 3.7, "titre": "LA PEUR",
           "gauche": {"icone": "cadenas", "titre": "Attendre", "lignes": ["elle reste"]},
           "droite": {"icone": "eclair", "titre": "Agir", "lignes": ["elle s'en va"]},
           "temps": [2282.7, 2283.9]}])

# PO5 — ton prix toujours un peu en dessous de ta valeur ; trop cher ? monte en compétence.
reel("reel-polo-prix", "Ton prix vs ta valeur", [
  M("m", 2359.92, 2363.90, "serre"),                 # m00 hook : ton prix, un peu en dessous de ta valeur
  M("m", 2364.50, 2372.95, "large"),                 # m01 « trop cher » : il y a un problème, réagir vite
  M("m", 2374.12, 2377.30, "serre"),                 # m02 te former, monter en compétence (b-roll)
  M("m", 2378.65, 2382.90, "large"),                 # m03 tu ne baisses pas ton prix, tu t'élèves
  M("m", 2383.20, 2390.82, "large"),                 # m04 sinon, baisser ton prix (carte)
  M("m", 2391.20, 2394.30, "serre"),                 # m05 pas le bon schéma
 ], ["ton prix", "en dessous", "la valeur", "trop élevé", "un problème", "réagir vite", "te former", "compétence",
     "plus de valeur", "baisses pas", "même prix", "t'élever", "différencie", "bon schéma"],
 broll=[{"src": A1, "de": 28.0, "vf": crop(.5), "morceau": 2, "at": 2375.1, "dur": 1.8}],
 schemas=[{"type": "vs", "morceau": 4, "at": 2383.25, "dur": 7.5, "titre": "« C'EST TROP CHER »",
           "gauche": {"icone": "hausse", "titre": "Tu te formes", "lignes": ["même prix"]},
           "droite": {"icone": "baisse", "titre": "Rien ne change", "lignes": ["tu baisses"]},
           "temps": [2383.4, 2389.4]}])

# PO6 — le cerveau va vers le confort : baisser les prix, c'est la facilité.
reel("reel-polo-confort", "La facilité, c'est de baisser les prix", [
  M("m", 2435.38, 2439.38, "serre"),                 # m00 hook : la facilité de baisser les prix
  M("m", 2418.84, 2423.50, "large"),                 # m01 si j'ai un concept, monter les gars en compétence
  M("m", 2428.55, 2432.92, "large"),                 # m02 non : qu'ils montent en compétence
  M("m", 2439.70, 2446.84, "large"),                 # m03 le cerveau fait ce qui est confortable (carte)
  M("m", 2453.18, 2455.56, "serre"),                 # m04 mettre la main dans le cambouis, c'est dur
  M("m", 2455.92, 2458.26, "large"),                 # m05 si t'arrives à le faire, c'est bon
  M("m", 2461.80, 2462.60, "serre"),                 # m06 il faut se dépasser
  M("m", 2463.34, 2469.60, "large"),                 # m07 le cerveau te ramène vers le confortable
 ], ["la facilité", "baisser les prix", "compétence", "meilleurs", "le confort", "le cerveau", "confortable",
     "cambouis", "c'est dur", "c'est bon", "se dépasser", "confortable pour toi"],
 schemas=[{"type": "checks", "morceau": 3, "at": 2439.75, "dur": 7.0, "titre": "LE CERVEAU CHOISIT",
           "lignes": [["Le facile", True], ["Le confortable", True], ["Se dépasser", False]],
           "temps": [2441.1, 2442.4, 2445.1], "verdicts": [2441.9, 2443.0, 2446.0]}])

# PO7 — nourris-toi de bonnes choses ; tu es responsable de tes choix.
reel("reel-polo-responsable", "T'es responsable de tout", [
  M("m", 2762.62, 2764.82, "serre"),                 # m00 hook : t'es responsable de tout dans la vie
  M("m", 2673.05, 2674.80, "large"),                 # m01 à toi de te nourrir
  M("m", 2676.25, 2681.66, "large"),                 # m02 je lis, j'écoute des podcasts (carte)
  M("m", 2682.28, 2689.05, "serre"),                 # m03 les gens négatifs : je limite le temps
  M("m", 2738.18, 2739.36, "serre"),                 # m04 tu peux choisir, c'est des choix
  M("m", 2740.55, 2746.04, "large"),                 # m05 on est responsable de la vie qu'on a
  M("m", 2765.10, 2766.02, "serre"),                 # m06 à partir du moment où tu comprends ça
  M("m", 2769.04, 2769.50, "serre"),                 # m07 ça va mieux
  M("m", 2771.14, 2775.00, "large"),                 # m08 tout ce qui se passe, t'es responsable
 ], ["responsable", "te nourrir", "lis beaucoup", "podcasts", "bonnes choses", "négatifs", "limiter", "choisir",
     "des choix", "fréquentation", "ça va mieux", "indirectement"],
 schemas=[{"type": "checks", "morceau": 2, "at": 2676.3, "dur": 5.3, "titre": "JE ME NOURRIS DE",
           "lignes": [["Lectures", True], ["Podcasts", True], ["Bonnes choses", True]],
           "temps": [2676.5, 2677.3, 2681.0], "verdicts": [2676.9, 2677.8, 2681.3]}])

# PO8 — c'est pour ça qu'il y a un prof (sinon on mettrait tout sur e-learning).
reel("reel-polo-prof", "C'est pour ça qu'il y a un prof", [
  M("r", 1330.16, 1332.86, "serre"),                 # m00 hook : c'est pour ça qu'il y a un prof
  M("r", 1313.94, 1318.14, "large"),                 # m01 ce qui m'importe : argumenter face au jury
  M("r", 1319.54, 1325.46, "serre"),                 # m02 posez des questions si vous avez des flous
  M("r", 1325.64, 1329.92, "large"),                 # m03 comme l'anat et la physio (carte)
 ], ["un prof", "e-learning", "argumenter", "jury", "poser des questions", "flous", "l'anat", "physio",
     "pas compris"],
 schemas=[{"type": "vs", "morceau": 3, "at": 1325.7, "dur": 4.2, "titre": "APPRENDRE",
           "gauche": {"icone": "livre", "titre": "Seul", "lignes": ["tu bloques"]},
           "droite": {"icone": "bulle", "titre": "Avec un prof", "lignes": ["tu demandes"]},
           "temps": [1325.9, 1327.3]}])
