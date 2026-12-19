"""Corrections de sous-titres Polo (même nombre de mots que la transcription, pour garder les instants)."""
import json
FIX = {("reel-polo-securite", 4): "Ça dépend de la boîte. La boîte, elle fait faillite, tu dégages avec.",
       ("reel-polo-imposteur", 3): "Donc là, il faut que tu ailles récupérer de l'expérience.",
       ("reel-polo-prix", 1): "C'est très problématique quand tu entends que le prix est trop élevé par rapport à ce que tu délivres. Là, il y a un problème. Il faut réagir vite.",
       ("reel-polo-confort", 1): "Si j'ai un concept, les gars qui travaillent dans le concept, les monter en compétence, faire en sorte qu'ils soient meilleurs.",
       ("reel-polo-confort", 2): "Non, on va faire en sorte qu'ils montent en compétence et s'ils n'arrivent pas à monter, on va recruter quelqu'un d'autre.",
       ("reel-polo-prof", 3): "C'est comme _ l'anat et la physio, des fois vous avez des questions, je ne sais pas moi, je n'ai pas compris ça.",
       ("reel-polo-responsable", 2): "Moi je lis beaucoup, j'écoute beaucoup de podcasts, _ _ _ _ _ _ _ _ mais je me nourris de bonnes choses.",
       ("reel-polo-etapes", 3): "Indépendant, l'année 1, salarié plus premier client, année 2, mixte, année 3, indépendant majoritaire."}
for (nom, i), t in FIX.items():
    f = f"videos/{nom}/plan.json"; p = json.load(open(f)); p["morceaux"][i]["texte"] = t
    json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print(nom, i, "ok")
# Carte « C'est trop cher » : la 2e case arrivait trop tard (6 s d'attente).
f = "videos/reel-polo-prix/plan.json"; p = json.load(open(f)); p["schemas"][0]["temps"] = [2383.4, 2386.4]
json.dump(p, open(f, "w"), ensure_ascii=False, indent=1); print("prix carte ok")
