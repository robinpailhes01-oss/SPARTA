# État — montages Sparta (21/12/2026)

## Fait
- Témoignages adhérents Coaching (Jennifer, Julien, Eline, Manon, Lisa, Daisy, Anaïs, Nicolas) : validés.
- Témoignage du coach **Mourad** (Académie) : `videos/temoignage-mourad/`, 53 s, sans musique (source 848×480, image un peu molle).
- **30 reels tirés des interventions de Lucas**, tous sans musique, sous-titres Montserrat, carte de fin avec le logo seul
  (Académie ; un seul Coaching : « Seul, ça ne marche pas »).
  Chaque reel est vérifié avant envoi (tête jamais coupée, sous-titres relus, pas d'image parasite, son ~ −17 dB).

  | Intervention | Reels | Dossier des fichiers finis | Plans |
  |---|---|---|---|
  | Mindset (27 min) | 8 | `rushes/finis/mindset/` | `work/mindset/` |
  | Parcours pro | 6 | `rushes/finis/parcours/` | `work/parcours/` |
  | Décembre (67 min) | 8 : diplôme, énergie, salle seule (Coaching), IA, technique, réseaux, sens, satisfaire | `rushes/finis/decembre/` | `work/decembre/make_plans.py` + `fixes.py` |
  | Polo beige (47 min) | 8 : sécurité, étapes, imposteur, peur, prix, confort, responsable, prof | `rushes/finis/polo/` | `work/polo/make_plans.py` + `fixes.py` |

- **6 vidéos Académie tirées du tournage du 1er décembre** (dossiers Drive « PLANS 02/12 » et « Témoignage Franck Romano ») :
  témoignages d'élèves CQP **Naïla, Juliette, Mahé, Julien, Franck** + reel « Coach et nutrition » (extrait de Mahé).
  Fichiers : `rushes/finis/academie-temoignages/`, plans : `work/plans0212/make_plans.py` + `fixes.py`.
  B-rolls = le cours du même jour (on voit ces élèves en classe, et le formateur). Question de l'intervieweur coupée.
  **Version 3 (21/12, retours de Robin)** rendue, vérifiée et envoyée : fondus entre les plans, schéma en haut de l'image
  (plus d'écran noir), mots réparés (« très professionnels », « magistraux », « 25 ans », « Sparta m'a apporté »),
  rires de Juliette retirés, plus de B-rolls. Attend l'avis de Robin puis la validation de Lucas.
  Pas d'images de Franck à l'entraînement pour l'instant (demandé à Robin).
  Retiré : « financement très intéressant » (Mahé), « bien gagner votre vie » (Franck), « débuter dès janvier » (Juliette).
- Méthode : `make_plans.py` écrit les `plan.json`, puis `fixes.py` (corrections de sous-titres, même nombre de mots),
  puis assemble → engine → timeline_check → `work/render_seb.sh` → `work/finalise.sh`. Toujours un rendu à la fois.
- Polo : Lucas recadré serré (810×1440 agrandi) pour garder les élèves hors champ (on voit au plus le haut d'une chevelure de dos, sous les sous-titres).
- Règles de Lucas respectées : chiffres d'argent retirés (60 000 €, 1 000 €, 4 000 €/mois…), pas de « dépression »,
  pas de noms de concurrents ni d'élèves, pas de promesse de diplôme, d'emploi ou de financement.
- `parcours.mov`, `polo.mov`, `decembre.mov` effacés du disque local (copie du Drive) pour faire de la place.

## Carte de fin (signature)
- 22/12 : les 31 vidéos (30 reels + Mourad) refaites avec le logo seul, vérifiées et envoyées à Robin. Il les dépose lui-même dans le Drive « Montage fini » de Lucas.
- Logo seul, sans texte dessous (décision du 20/12). L'appel à l'action va dans la légende de la publication.
- Académie → logo SPARTA ACADÉMIE ; Coaching → logo « Centre de coaching privé ».
- Les anciennes versions avec le texte sous le logo (Daisy, Eline, Jennifer, Lisa, Manon) sont rangées dans `rushes/anciennes-versions/`.
- En cours le 21/12 : nouveau rendu des 30 reels d'interventions + Mourad (`work/sans_cta/rendu.sh`, journal `rendu.log`).

## À faire
- Retour de Robin / Lucas sur les 30 reels. Lucas doit valider « J'ai perdu le sens » (histoire personnelle).
- « Ta sécurité, c'est ta compétence » critique le CDI : à faire valider par Lucas avant publication.
- Retour de Robin / Lucas sur les 6 vidéos Académie (élèves : accord de publication à confirmer par Lucas).
- Mettre les reels finis dans le Drive (dossier Montage fini) si Robin le veut.

## Questions ouvertes
- Logo Académie : reçu de Robin le 20/12, en place sur les 6 vidéos Académie (`assets/brand/logo_academie_or_blanc.png`).
- Mourad en meilleure qualité ?
- Accord écrit pour la photo avant/après de Nicolas ?

## Drive de Robin plein (22/12)
- Vidéos lourdes déjà exploitées, à supprimer par Robin (je ne peux pas) : IMG_5333 2.MOV (Parcours pro, 11,5 Go, copie chez Lucas), IMG_5280 3.MOV (cours 43 min, reels 28-35, 18,7 Go), IMG_5279 4.MOV (14,8 Go, sans doute le cours de 44 min, à vérifier). Puis vider la corbeille.

## Retours de Robin du 22/12 (Mindset et Parcours pro)
- Mindset 5 « le pire » (« normale ») et Mindset 8 « responsabilité » (« coaching ») : mots entiers. Refaits, vérifiés et envoyés.
- Parcours 1 « à fond » (« vision »), 2 « compétence » (mots entiers, blancs retirés, schéma en haut et réduit pour ne pas passer sur la tête), 3 « cours vivants » (dernier mot), 5 « niveau » (schéma 7 s, fin jusqu'à « il n'y a pas longtemps »). Refaits, vérifiés et envoyés.
- Mindset 4 et 6, Parcours 4 et 6, Polo 1 : validés par Robin.
- Test Higgsfield sur Mindset « excuses » : dans rushes/finis/tests/, en attente de l'avis de Robin. 40 crédits restants.
- Source Parcours pro re-téléchargée dans rushes/interventions/parcours.mov (copie de Lucas).
- 23/12 : Parcours 1 refait (« ça m'éclatait » en entier). Robin valide le reste. Les 42 vidéos lui ont été renvoyées, triées par série, pour qu'il les mette dans le Drive « Montage fini ».
- Prochaines livraisons : dans le Drive de Lucas (lien à demander à Lucas ; c'est lui qui dépose les fichiers).
