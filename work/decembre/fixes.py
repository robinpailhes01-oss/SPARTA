"""Corrections des sous-titres (whisper) et des points d'entrée des reels décembre. À lancer après make_plans.py."""
import json
F = {
 "reel-dec-diplome": {"texte": {
   3: "Encore une fois, le droit d'exercer, c'est CQP. La certification Pilates.",
   4: "Se spécialiser, c'est un exemple, c'est une expertise qui vous différencie."}},
 "reel-dec-energie": {"in": {5: 1421.40}, "texte": {
   5: "Continuer de te former, continuer de prendre confiance en toi."}},
 "reel-dec-ia": {"texte": {
   3: "Une structure physique, il y a moins de possibilités de créneaux, il y a moins de possibilités financières, mais par contre, c'est beaucoup plus sûr."}},
 "reel-dec-technique": {"texte": {
   0: "Tu peux être le meilleur coach du monde avec les meilleurs protocoles, sans clients, pas de résultats, pas de recommandations, pas d'argent pour vivre de ta passion.",
   1: "Et au début, les coachs, quand ils passent un CQP ou un BP, ils ont du mal à avoir des résultats sur leurs clients.",
   2: "Ils sont trop sur la technique, la technique, la technique, la technique. Ils se forment trop sur la technique.",
   3: "Pas assez sur les quatre leviers qu'on vient de voir. C'est le côté un peu développement d'activité.",
   4: "Il y a des coachs qui cartonnent, ils font même pas faire de soulevé de terre à leurs clients.",
   5: "Le soulevé de terre, il est parfait, mais il ne gagne pas d'argent."}},
 "reel-dec-reseaux": {"in": {0: 3146.30}, "texte": {
   0: "Avoir l'air de cartonner sur les réseaux, ce n'est pas bien vivre à la fin du mois. Ça veut rien dire du tout.",
   3: "Un business solide, ça se construit dans l'ombre. Ce qu'on voit, c'est le succès qui pète rapidement, mais ce qu'on ne voit pas, _"}},
 "reel-dec-sens": {"in": {7: 1920.70}, "texte": {
   3: "Les tunnels, j'avais des leads de partout.",
   4: "Des sous, il y en a, mais à l'arrivée, plus du tout aligné.",
   5: "Je n'avais plus le temps de rien.",
   7: "Je le fais parce que ça me remet du contact humain, ça me nourrit, l'échange avec les autres.",
   8: "_ _ Je suis mieux dans ma peau quand je coache."}},
 "reel-dec-satisfaire": {"in": {3: 2854.50}, "texte": {
   2: "Même si tu mets des actions,",
   3: "Un bon cadeau pour sa femme, ou tu mets des trucs en plus, venez avec un partenaire, c'est des petits trucs, mais s'il n'est pas satisfait, il ne rebondira pas sur des trucs comme ça.",
   4: "Mais si tu n'as pas de résultat avec ton client, il n'en voudra pas de ta carte cadeau de recommandation, il ne voudra pas recommander ton coaching."}},
}
for nom, fx in F.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f))
    for i, t in fx.get("texte", {}).items(): p["morceaux"][i]["texte"] = t
    for i, a in fx.get("in", {}).items(): p["morceaux"][i]["in"] = a
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1)

# Cadrages : en plan serré, la tête de Lucas sortait du cadre à droite (hook « technique » et « IA ») → plan large.
CAD = {"reel-dec-technique": {0: "large", 1: "large", 2: "large", 4: "serre", 5: "large"},
       "reel-dec-ia": {0: "large", 1: "serre"}}
for nom, c in CAD.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f))
    for i, v in c.items(): p["morceaux"][i]["cadrage"] = v
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1)
