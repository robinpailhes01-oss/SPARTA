"""Corrections de sous-titres et de coupes des reels Parcours pro."""
import json
F = {
 "reel-parcours-competence": {"texte": {
   3: "Nouvelles attentes clients, méthodes, outils, évolution réglementaire, votre projet doit évoluer avec vos compétences.",
   4: "Une mauvaise logique, ce serait une logique un peu opportuniste. Je fais une formation Pilates ou kettlebell parce que j'ai vu sur Instagram que c'était la mode en ce moment."},
   "out": {2: 71.8}},                                    # « il faut se spécialiser » était coupé
 "reel-parcours-niveau": {"texte": {
   3: "Des personnes qui ont des standards beaucoup plus hauts et qui sont à un niveau beaucoup plus haut et qui vous évaluent à vous, peut-être qu'ils vous mettent un sur cinq.",
   4: "On en apprend toujours. J'ai encore fait des formations. Ça fait 10 ans que je suis coach et que j'ai accompagné je ne sais pas combien de personnes. J'ai encore fait des formations."}},
 "reel-parcours-veille": {"texte": {0: "Faire _ la veille n'est pas scroller sur Insta ou TikTok."},
   "out": {3: 672.6, 4: 686.9}},                         # coupe nette après « pas plus » ; « en conséquence » entier
 "reel-parcours-cours-vivants": {"texte": {
   0: "Si tu passes ton CQP, ta certif Pilates, mais que c'est hyper chiant, les gens ne s'amusent pas,",
   1: "tu n'animes pas tes cours, tu ne mets pas le feu dans tes cours.",
   6: "Il faut que tu te protèges. Loi, prérogatives, sécurité. Tout ça, il faut que tu l'aies. En cas de contrôle, sinon tu fermes la boutique.",
   7: "Après, derrière, il faut que tu vives. Donc, il faut que ton studio soit rempli."}},
 "reel-parcours-a-fond": {"texte": {
   1: "Cardio boxing, ça je pouvais l'assurer. Circuit training, je pouvais l'assurer même s'ils étaient 15 ou 20. Franchement, moi ça m'éclatait.",
   3: "Vous, c'est quelque chose qui vous ferait peur, ça, si vous vous bossez dans une salle et que le patron, il vous demande, allez, s'il te plaît, dépanne. La prof, elle est malade, elle n'est pas là, ou même là. Est-ce que tous les mardis _ soir, tu peux assurer un cours où ils sont 20 ?",
   4: "Ouais, à tester, mais à s'engager aussi, s'il a besoin de toi toutes les semaines récurrentes. C'est partie du boulot. Pour moi, c'est partie du boulot. Après, c'est une vision."}},
}
for nom, fx in F.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f))
    for i, t in fx.get("texte", {}).items(): p["morceaux"][i]["texte"] = t
    for i, o in fx.get("out", {}).items(): p["morceaux"][i]["out"] = o
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1)
