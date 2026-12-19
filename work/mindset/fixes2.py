"""Corrections de sous-titres du lot 2 (même nombre de mots que la transcription ; « _ » retire un mot)."""
import json
F = {
 "reel-mindset-le-pire": {
  4: "Alors que combien de fois il s'est passé le pire qu'on avait imaginé.",
  5: "C'est comme les personnes qui font des one-man-show, qui ont le trac avant de passer sur scène. Elle ne part jamais, mais elle s'atténue fort avec le temps.",
  6: "_ Du coup, tu banalises un peu la situation, elle devient normale."},
 "reel-mindset-autoroute": {
  3: "Donc même si la première année, ces personnes te passent un peu devant, fais confiance au temps.",
  5: "Il y en a qui s'accrochent six mois, mais ils vont s'accrocher six mois. Ceux qui vont s'accrocher un an, deux ans, trois ans, ils vont mettre tout le monde à l'amende _ au bout d'un an. Et après, tu as trois ans d'avance sur les nouveaux."},
 "reel-mindset-excuses": {
  0: "Arrête de parler, fais. Ce genre de phrase, ça ne marche jamais.",
  1: "Ils ont toujours un truc pour dire qu'ils font péter l'entraînement parce qu'ils sont pas en forme, ils se cherchent tout le temps des excuses.",
  4: "Donc si tu lui dis maintenant, arrête de parler, agis. Ouais, mais il a un point de blocage, il ne peut pas.",
  5: "C'est trouver le point de blocage qui fait que, pourquoi, il parle et il n'agit pas."},
 "reel-mindset-responsabilite": {
  0: "Si tu ne mets pas des actions en place, je ne peux plus rien faire pour toi. Ça, c'est la limite de ton coaching.",
  3: "Mais si tu veux atteindre ton objectif, ton point de blocage, il est là. Si tu n'es pas prêt à faire ce qu'il faut pour péter le point de blocage pour qu'on avance, moi, je suis limité dans mon rôle de coach."},
 "reel-mindset-penseur": {
  0: "Entre le penseur et celui qui fait. Dans tous les cas, le penseur, il reste au stade de la pensée parce qu'il a un point de blocage. Une peur, une croyance limitante ou un point de blocage."},
}
for nom, fx in F.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f))
    for i, t in fx.items():
        p["morceaux"][i]["texte"] = t
    if nom == "reel-mindset-penseur":
        p["morceaux"][2]["out"] = 449.8          # « le point de blocage » était coupé
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1)
