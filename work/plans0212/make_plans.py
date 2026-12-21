"""Témoignages d'élèves Sparta Académie (Drive : PLANS 02/12 > 4 témoignages, et Témoignage Franck Romano).
4 interviews DJI verticales 1512x2688 SDR (1er déc.) + Franck (iPhone 4K HLG : IMG_5664 vertical tourné, IMG_5665
horizontal recadré). Plans de coupe : le cours du même jour (dossier « rushes > sparta »), où l'on voit ces élèves.
Question de l'intervieweur toujours coupée. Sans musique. Appel Académie partout.
Usage : python3 work/plans0212/make_plans.py"""
import json, os
R = "rushes/plans0212/"
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,fps=30,unsharp=5:5:0.4")
DJI = "scale=1080:1920:flags=lanczos,fps=30"
def B(k): return R + f"broll/b{k}.mp4"
ACA = "DEMANDE LE **PROGRAMME**"
def M(p, a, b, cad, flips=None, texte=None):
    d = {"prise": p, "in": a, "out": b, "qui": "T", "cadrage": cad}
    if flips: d["flips"] = flips
    if texte: d["texte"] = texte
    return d
def reel(nom, titre, prises, vf, cadres, OFF, morceaux, keywords, hook, broll=(), schemas=(), cta=ACA):
    plages = sorted((m["in"] + OFF[m["prise"]], m["out"] + OFF[m["prise"]]) for m in morceaux)
    assert all(a[1] <= b[0] for a, b in zip(plages, plages[1:])), nom + " : morceaux qui se chevauchent"
    for b in broll:
        m = morceaux[b["morceau"]]
        assert m["in"] + 0.2 <= b["at"] and b["at"] + b["dur"] <= m["out"] - 0.2, (nom, "b-roll hors morceau", b)
    sch = []
    for s in schemas:
        m = morceaux[s["morceau"]]; o = OFF[m["prise"]]
        assert m["in"] <= s["at"] and s["at"] + s["dur"] <= m["out"] + 0.05, (nom, "schéma hors morceau", s["titre"])
        s = dict(s)
        for k in ("temps", "verdicts"):
            if k in s: s[k] = [round(x + o, 3) for x in s[k]]
        sch.append(s)
    p = {"title": f"{titre} — Sparta Académie", "fps": 30, "modele": "large-v3", "prises": prises, "vf": vf,
         "cadres": cadres, "morceaux": morceaux, "broll": list(broll), "schemas": sch,
         "edl": {"cap_style": "epure", "cap_max_chars": 26, "sch_haut": True, "fondu_th": 0.3, "keywords": keywords,
                 "hook": {"text": hook, "dur": 5.0, "position": "bas"},
                 "end_card": {"logo": "assets/brand/logo_academie_or_blanc.png", "dur": 2.4}}}
    os.makedirs(f"videos/{nom}", exist_ok=True)
    json.dump(p, open(f"videos/{nom}/plan.json", "w"), ensure_ascii=False, indent=1)
    print(nom, round(sum(m["out"] - m["in"] for m in morceaux), 1), "s de parole")
def dji(f, origin, nom, titre, morceaux, keywords, hook, broll=(), schemas=()):
    cad = {"t": {"T": {"origin": origin, "tight_scale": 1.35, "wide_scale": 1.0}}}
    reel(nom, titre, {"t": R + f"temoignages/{f}.mp4"}, {"t": DJI}, cad, {"t": 0}, morceaux, keywords, hook,
         broll, schemas)

# NAÏLA — future prof de Pilates : sceptique sur la muscu, elle s'y régale aujourd'hui.
dji("t42", "45% 32%", "temoignage-naila", "Témoignage Naïla", [
  M("t", 212.85, 217.70, "serre"),          # m00 hook : agréablement surprise, aujourd'hui je me régale
  M("t", 7.00, 8.50, "large"),              # m01 je m'appelle Naïla
  M("t", 13.45, 17.00, "serre"),            # m02 je fais ce CQP pour devenir prof de Pilates (b-roll elle en cours)
  M("t", 63.25, 64.60, "large"),            # m03 le Pilates, je pratiquais déjà
  M("t", 65.85, 74.15, "large"),            # m04 biomécanique, le corps, la musculation (carte)
  M("t", 74.70, 78.95, "large"),            # m05 ça m'a énormément appris
  M("t", 107.60, 110.30, "serre"),          # m06 ils nous suivent sur ce qu'on veut faire (b-roll)
  M("t", 131.95, 137.18, "large"),          # m07 le rapport avec les intervenants, très professionnels
  M("t", 138.60, 143.07, "serre"),          # m08 dans la discussion, pas des cours magistraux (b-roll prof)
  M("t", 147.55, 150.75, "large"),          # m09 ça facilite l'échange et la compréhension (b-roll elle)
  M("t", 207.40, 212.50, "serre"),          # m10 j'étais sceptique sur la musculation
  M("t", 229.80, 232.65, "large"),          # m11 j'ai complètement changé d'avis
 ], ["agréablement surprise", "me régale", "Naïla", "professeur de pilates", "pratiquais déjà", "biomécanique",
     "le corps", "musculation", "énormément appris", "nous suivent", "intervenants", "professionnels",
     "discussion", "cours magistraux", "l'échange", "compréhension", "sceptique", "changé d'avis"],
 "Naïla, élève CQP | « Je me **régale** »",
 broll=[{"src": B("0027"), "de": 0.6, "morceau": 2, "at": 14.9, "dur": 1.8},
        {"src": B("0039"), "de": 6.2, "morceau": 6, "at": 108.0, "dur": 1.8},
        {"src": B("0077"), "de": 1.0, "morceau": 8, "at": 139.4, "dur": 2.0},
        {"src": B("0048"), "de": 0.1, "morceau": 9, "at": 148.2, "dur": 1.6}],
 schemas=[{"type": "checks", "morceau": 4, "at": 67.3, "dur": 6.8, "titre": "J'AI DÉCOUVERT",
           "lignes": [["La biomécanique", True], ["Le corps", True], ["La musculation", True]],
           "temps": [67.6, 69.2, 73.4], "verdicts": [68.2, 69.7, 73.9]}])

# JULIETTE — maman à plein temps pendant 7 ans, la formation l'a remise dans le monde du travail.
dji("t43", "42% 30%", "temoignage-juliette", "Témoignage Juliette", [
  M("t", 146.30, 149.40, "serre"),          # m00 hook : ça m'a remis un pied dans le monde du travail
  M("t", 13.50, 14.95, "large"),            # m01 je m'appelle Juliette
  M("t", 15.00, 21.60, "serre"),            # m02 coach pour accompagner des transformations physiques
  M("t", 141.00, 145.70, "large"),          # m03 j'étais maman à plein temps pendant sept ans
  M("t", 76.60, 82.90, "serre"),            # m03 formée par des professionnels, des coachs qui ont de l'expérience
  M("t", 85.40, 91.00, "large"),            # m04 beaucoup sur le terrain, beaucoup de pratique (b-roll pratique)
  M("t", 149.70, 155.15, "large"),          # m05 pas seulement théorique : travailler sur le terrain (carte)
  M("t", 155.60, 157.95, "serre"),          # m06 tous les aspects du métier
  M("t", 227.95, 230.00, "large"),          # m07 très bien encadrés par les formateurs (b-roll elle)
  M("t", 240.00, 242.15, "serre"),          # m08 c'est pas juste nous donner des informations
  M("t", 242.75, 247.60, "large"),          # m09 c'est nous armer pour ce qui nous attend
  # « ça m'a vraiment lancée » (fin) retiré : elle rit en le disant (retour Robin du 21/12)
 ], ["monde du travail", "Juliette", "coach sportif", "transformations physiques", "professionnels",
     "l'expérience", "terrain", "pratiques", "théorique", "aspects du métier", "encadrés", "formateurs",
     "informations", "armer", "maman", "sept ans"],
 "Juliette, élève CQP | maman à plein temps | pendant **7 ans**",
 broll=[{"src": B("0069"), "de": 70.0, "morceau": 2, "at": 17.7, "dur": 1.9},
        {"src": B("0084"), "de": 5.0, "morceau": 4, "at": 79.6, "dur": 1.9},
        {"src": B("0069"), "de": 42.0, "morceau": 5, "at": 87.6, "dur": 2.2},
        {"src": B("0086"), "de": 2.0, "morceau": 7, "at": 156.55, "dur": 1.15},
        {"src": B("0047"), "de": 0.1, "morceau": 8, "at": 228.2, "dur": 1.6},
        {"src": B("0036"), "de": 9.0, "morceau": 10, "at": 244.0, "dur": 1.8}],
 schemas=[{"type": "vs", "morceau": 6, "at": 149.75, "dur": 5.3, "titre": "LA FORMATION",
           "gauche": {"icone": "livre", "titre": "La théorie", "lignes": ["en cours"]},
           "droite": {"icone": "haltere", "titre": "Le terrain", "lignes": ["en pratique"]},
           "temps": [150.6, 153.4]}])

# MAHÉ — ex-data analyste, elle cherchait un métier qui a du sens.
dji("t44", "48% 34%", "temoignage-mahe", "Témoignage Mahé", [
  M("t", 131.00, 134.40, "serre"),          # m00 hook : j'ai tout appris sur le métier de coach
  M("t", 14.70, 16.50, "large"),            # m01 je m'appelle Mahé, 25 ans
  M("t", 46.25, 51.65, "serre", texte="Vu que j'étais data analyste avant, je m'ennuyais pas mal au bureau, j'avais besoin d'un métier qui fait sens."),
  M("t", 134.45, 141.90, "large"),          # m03 mes petits micmacs, les vidéos TikTok
  M("t", 142.05, 147.65, "large"),          # m04 c'est du concret : protocoles, charges, répétitions (carte)
  M("t", 150.80, 153.75, "large"),          # m05 suivre un pratiquant, mesurer sa progression (b-roll)
  M("t", 98.60, 102.80, "serre"),           # m06 des bons formateurs, bien accompagnés (b-roll prof)
  M("t", 252.55, 253.22, "large"),          # m07 Sparta m'a apporté
  M("t", 268.20, 268.92, "serre"),          # m08 de la confiance en moi
  M("t", 53.55, 63.20, "large"),            # m09 accompagner des personnes : la meilleure des missions
 ], ["tout appris", "Mahé", "25 ans", "data analyste", "ennuyais", "fait sens", "micmacs", "TikTok", "concret",
     "protocoles", "charges", "répétitions", "pratiquant", "progression", "formateurs", "accompagnés",
     "confiance en moi", "meilleure des missions"],
 "Mahé, 25 ans | ex-data **analyste**",
 broll=[{"src": B("0030"), "de": 2.0, "morceau": 3, "at": 136.3, "dur": 1.8},
        {"src": B("0033"), "de": 3.0, "morceau": 5, "at": 151.2, "dur": 1.8},
        {"src": B("0092"), "de": 9.0, "morceau": 6, "at": 100.0, "dur": 1.9},
        {"src": B("0090"), "de": 2.0, "morceau": 9, "at": 55.0, "dur": 2.0},
        {"src": B("0086"), "de": 28.0, "morceau": 9, "at": 58.4, "dur": 1.8}],
 schemas=[{"type": "icones", "morceau": 4, "at": 143.6, "dur": 4.0, "titre": "DU CONCRET", "colonnes": 3,
           "items": [{"icone": "contrat", "texte": "Les protocoles"}, {"icone": "haltere", "texte": "Les charges"},
                     {"icone": "cible", "texte": "Les répétitions"}],
           "temps": [145.2, 146.4, 147.0]}])

# MAHÉ (bis) — coach et nutrition : conseiller oui, peser les grammages non.
dji("t44", "48% 34%", "reel-aca-nutrition", "Coach et nutrition", [
  M("t", 310.75, 315.45, "serre"),          # m00 hook : les grammages, on n'est pas autorisé
  M("t", 297.85, 302.10, "large"),          # m01 on peut donner des indications au niveau nutritionnel
  M("t", 302.20, 310.25, "serre"),          # m02 sucré le matin : plutôt une protéine et un fruit (b-roll)
  M("t", 315.75, 318.80, "large"),          # m03 une formation complémentaire en diététique (carte)
  M("t", 324.60, 327.95, "serre"),          # m04 tu as plusieurs leviers
  M("t", 328.30, 337.00, "large"),          # m05 musculation, nutrition, dépense journalière (carte)
  M("t", 337.60, 339.55, "serre"),          # m06 le levier nutrition, hyper important
  M("t", 342.05, 346.85, "large", texte="Et ça, du coup, chez Sparta, on l'apprend de connaître les macros, les protéines, les lipides, les glucides."),
 ], ["grammages", "pas autorisé", "indications", "nutritionnel", "sucré", "protéine", "un fruit",
     "complémentaire", "diététique", "leviers", "musculation", "nutrition", "dépenses journalières",
     "hyper important", "Sparta", "macros"],
 "Coach sportif | la **nutrition** : | jusqu'où ?",
 broll=[{"src": B("0057"), "de": 1.0, "morceau": 2, "at": 307.9, "dur": 1.9},
        {"src": B("0059"), "de": 2.5, "morceau": 6, "at": 337.9, "dur": 1.4},
        {"src": B("0033"), "de": 20.0, "morceau": 7, "at": 343.9, "dur": 2.0}],
 schemas=[{"type": "vs", "morceau": 3, "at": 315.8, "dur": 3.0, "titre": "CONSEILLER ≠ PRESCRIRE",
           "gauche": {"icone": "bulle", "titre": "Le coach", "lignes": ["des conseils"]},
           "droite": {"icone": "diplome", "titre": "Le diététicien", "lignes": ["les grammages"]},
           "temps": [316.0, 317.6]},
          {"type": "checks", "morceau": 5, "at": 328.35, "dur": 8.6, "titre": "LES 3 LEVIERS",
           "lignes": [["Musculation", True], ["Nutrition", True], ["Dépense du quotidien", True]],
           "temps": [328.9, 331.4, 334.6], "verdicts": [329.4, 331.9, 335.4]}])

# JULIEN — 40 ans, entrepreneur dans l'immobilier : il savait s'entraîner, il a appris à programmer.
dji("t45", "47% 34%", "temoignage-julien-cqp", "Témoignage Julien", [
  M("t", 135.50, 136.95, "serre"),          # m00 hook : moi je savais m'entraîner
  M("t", 137.35, 141.80, "large"),          # m01 ce que je ne savais pas faire : programmer selon les objectifs
  M("t", 5.65, 9.95, "serre"),              # m02 Julien, 40 ans, entrepreneur dans l'immobilier
  M("t", 10.80, 17.75, "large"),            # m03 reconversion coach pour accompagner la transformation physique
  M("t", 22.90, 30.45, "serre"),            # m04 je suis passé par là, accompagné par un coach
  M("t", 34.20, 37.95, "large"),            # m05 envie d'aider les personnes à faire la même chose
  M("t", 105.85, 111.35, "serre"),          # m06 que des professionnels qui coachent (b-roll prof)
  M("t", 142.15, 148.65, "large"),          # m07 analyser un profil, besoins, antécédents, adapter (carte)
  M("t", 153.30, 156.00, "serre"),          # m08 adapté en fonction de chacun (b-roll lui)
  M("t", 181.55, 186.65, "large", texte="Moi quand je suis rentré ici, j'avais pour projet de lancer du coaching 100 % en ligne."),
  M("t", 193.40, 197.70, "serre"),          # m10 ouvert à l'entraînement fonctionnel en présentiel
  M("t", 199.30, 202.70, "large"),          # m11 plus tard, monter mon propre centre de coaching privé
 ], ["m'entraîner", "programmer", "objectifs", "Julien", "40 ans", "l'immobilier", "reconversion",
     "transformation physique", "accompagner", "coach", "aider", "professionnels", "vrais coaches", "analyser",
     "besoins", "antécédents", "adapter", "chacun", "en ligne", "fonctionnel", "présentiel", "centre"],
 "Julien, 40 ans | ex-entrepreneur | dans l'**immobilier**",
 broll=[{"src": B("0063"), "de": 0.5, "morceau": 3, "at": 14.0, "dur": 1.8},
        {"src": B("0069"), "de": 20.0, "morceau": 4, "at": 26.0, "dur": 2.0},
        {"src": B("0069"), "de": 95.0, "morceau": 5, "at": 35.2, "dur": 1.8},
        {"src": B("0083"), "de": 3.0, "morceau": 6, "at": 106.6, "dur": 2.0},
        {"src": B("0026"), "de": 1.0, "morceau": 8, "at": 154.4, "dur": 1.5},
        {"src": B("0086"), "de": 23.0, "morceau": 10, "at": 194.4, "dur": 1.8},
        {"src": B("0083"), "de": 8.0, "morceau": 11, "at": 200.0, "dur": 1.8}],
 schemas=[{"type": "flow", "morceau": 7, "at": 142.2, "dur": 6.4, "titre": "PROGRAMMER",
           "etapes": [["Le profil"], ["Les besoins"], ["Les antécédents"], ["Adapter"]],
           "temps": [143.2, 144.2, 145.4, 148.2]}])

# FRANCK — 36 ans, ex-tatoueur, a changé de vie après une grosse perte de poids.
F1, F2 = R + "franck/IMG_5664.MOV", R + "franck/IMG_5665.MOV"
reel("temoignage-franck", "Témoignage Franck", {"a": F1, "b": F2},
     {"a": "scale=1080:1920:flags=lanczos," + TM, "b": "crop=1215:2160:1312:0,scale=1080:1920:flags=lanczos," + TM},
     {"a": {"T": {"origin": "47% 32%", "tight_scale": 1.7, "wide_scale": 1.25}},
      "b": {"T": {"origin": "50% 30%", "tight_scale": 1.45, "wide_scale": 1.0}}},
     {"a": 0, "b": 1000}, [
  M("a", 84.00, 88.60, "serre"),            # m00 hook : pas un simple numéro de dossier
  M("b", 11.35, 13.25, "large"),            # m01 je m'appelle Franck, 36 ans
  M("b", 13.38, 17.00, "serre"),            # m02 reconversion, j'ai été tatoueur
  M("a", 4.05, 10.00, "large"),             # m03 j'ai changé ma vie après une grosse perte de poids
  M("a", 12.60, 17.60, "serre"),            # m04 transmettre une perte de poids durable
  M("b", 28.05, 29.60, "large"),            # m05 une infrastructure de fou (b-roll salle)
  M("b", 31.00, 33.50, "serre"),            # m06 des profs qui savent de quoi ils parlent (b-roll prof)
  M("b", 35.10, 40.00, "large"),            # m07 sportif, diète, anato, physio, business (carte)
  M("a", 105.00, 108.80, "serre"),          # m08 de super intervenants, quand on a du mal à comprendre
  M("a", 111.10, 115.50, "large"),          # m09 ils prennent le temps avec chacun
  M("a", 45.95, 48.40, "serre"),            # m10 des gens qui nous tirent vers le haut
  M("a", 131.30, 133.70, "serre"),          # m11 ne doute plus, fonce et viens chez Sparta
 ], ["numéro de dossier", "être humain", "Franck", "36 ans", "reconversion", "tatoueur", "changé ma vie",
     "perte de poids", "transmettre", "durable", "infrastructure", "profs", "de quoi ils parlent", "business",
     "intervenants", "comprendre", "le temps", "chacun", "vers le haut", "fonce"],
 "Franck, 36 ans | ex-**tatoueur**",
 broll=[{"src": B("0069"), "de": 60.0, "morceau": 4, "at": 14.4, "dur": 2.0},
        {"src": B("0089"), "de": 20.0, "morceau": 5, "at": 28.3, "dur": 1.1},
        {"src": B("0092"), "de": 9.5, "morceau": 6, "at": 31.6, "dur": 1.6},
        {"src": B("0084"), "de": 15.0, "morceau": 8, "at": 106.3, "dur": 1.8},
        {"src": B("0077"), "de": 5.0, "morceau": 9, "at": 111.6, "dur": 2.0}],
 schemas=[{"type": "checks", "morceau": 7, "at": 35.15, "dur": 4.8, "titre": "AU PROGRAMME", "echelle": 0.66,
           "lignes": [["Le sport", True], ["La diète", True], ["Anato & physio", True], ["Le business", True]],
           "temps": [35.5, 36.7, 37.9, 39.4], "verdicts": [35.9, 37.1, 38.4, 39.7]}])
