# État — montages Sparta (19/12/2026)

## Fait
- Témoignages adhérents Coaching (Jennifer, Julien, Eline, Manon, Lisa, Daisy, Anaïs, Nicolas) : validés.
- Témoignage du coach **Mourad** (Académie, recrutement de coachs) : `videos/temoignage-mourad/`, 53 s, **sans musique**.
  - Source : Drive Académie « Témoignage Coach Mourad HASSANI.MP4 » (848×480, 2025), donc l'image est un peu molle une fois recadrée en vertical.
  - Plans de coupe tirés de « PLAN COACHING ACTION » (`work/mourad_broll.py`), un par idée (façade, salle privée, Technogym, coach + client, poignée de main, équipe).
  - 2 cartons plein écran (option moteur `sch_plein`) : « 30 h par semaine / 3 à 4 jours de repos » et « Un centre privé / Une méthode clé en main ».
  - Accroche « 4 000 à 5 000 € par mois » retirée (règle de Lucas : pas de promesse de revenus).
- **Intervention « Mindset »** de Lucas (27 min, 4K HDR, `rushes/interventions/mindset.mov`) → 3 reels Académie, sans musique, appel « DEMANDE LE PROGRAMME » :

  | Reel | Durée | Idée | Schéma / plans de coupe |
  |---|---|---|---|
  | `reel-mindset-interchangeable` | 37,7 s | l'info est partout, ce qui fait payer c'est l'accompagnement | « L'info vs Le coach », coach qui aide au squat, séance en small group |
  | `reel-mindset-cest-le-coach` | 36,2 s | même méthode Sparta pour tous, la différence c'est le coach | « L'émotion / La boîte à outils / Le tact », enseigne Sparta, coachs qui échangent |
  | `reel-mindset-poser-des-questions` | 34,7 s | ne pas dire au client pourquoi il vient : lui poser des questions | « Ce qui se cache derrière » (choc émotionnel, rupture/deuil, troubles alimentaires, éducation), coach à l'écoute |

  - Deux cadres tirés de la même vidéo 4K : Lucas en plan serré (recadrage natif) et la salle entière (il parle à ses élèves).
  - Plans : `work/mindset/make_plans.py` (crée les 3 `plan.json`), puis assemble → engine → `bash work/render_seb.sh <projet>` ; les 2 à 4 premières images noires remplacées par la 1re image.
  - Fichiers finis : `rushes/finis/mindset/` (non versionnés).
  - Dans « C'est le coach », la phrase « des coachs qui font perdre du poids **de dingue en trois mois** » a été coupée (règle : pas de promesse de kilos).

## Appels à l'action (19/12)
- Ajoutés sur Jennifer, Eline, Manon, Lisa, Daisy (fichiers finis du Drive, outil `tools/reel/add_cta.py`, carte de fin prolongée d'1 s) et sur Mourad (option `end_card.cta` du moteur).
- Pas encore faits : Anaïs, Nicolas, Julien (absents du dossier Montage fini).

## À faire
- Retour de Robin / Lucas sur les 3 reels Mindset ; d'autres passages possibles dans la même intervention (marché saturé « une autoroute pour ceux qui sont bons », peur et scénarios du cerveau).
- Interventions « Parcours pro », « polo beige », « décembre » ; nouveaux dossiers Drive : « PLANS 02/12 (Inter + 4 témoignages) » et « Témoignage Franck Romano ».
- Questions ouvertes : logo Académie pour la carte de fin ? Mourad en meilleure qualité ? Accord écrit pour la photo avant/après de Nicolas ?
