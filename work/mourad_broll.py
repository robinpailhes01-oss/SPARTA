"""Plans de coupe et schémas du témoignage du coach Mourad (chaque plan illustre la phrase dite à ce moment).
Usage : python3 work/mourad_broll.py  (après tools/reel/assemble_interview.py)"""
import json, subprocess, os
SRC = {"ac": "rushes/coaching/action1.mp4"}
P = {   # (source, début, fin, centre horizontal 0..1)
 "facade":   [("ac", 11.0, 12.5, .45)],                          # « Sparta Coaching privé »
 "salle":    [("ac", 38.1, 40.2, .5)],                           # « espace privatisé »
 "materiel": [("ac", 42.0, 43.4, .5)],                           # « le matériel est disponible »
 "techno":   [("ac", 17.45, 18.2, .5), ("ac", 54.0, 54.9, .45)],  # « Technogym »
 "process":  [("ac", 20.44, 21.88, .6), ("ac", 24.04, 25.0, .6)],# coach qui guide son client
 "fidele":   [("ac", 63.5, 64.0, .55), ("ac", 49.0, 49.9, .45)],  # « fidéliser vos clients »
 "equipe":   [("ac", 46.3, 47.85, .5)],                          # « l'élite »
}
PLAN = [("m03", 35.5, "facade"), ("m04", 74.9, "salle"), ("m04", 79.7, "materiel"), ("m05", 85.2, "techno"),
        ("m06", 177.6, "process"), ("m07", 215.9, "fidele"), ("m10", 405.6, "equipe")]
SCHEMAS = [
 {"type": "chiffre", "seg": "m01", "at": 300.4, "dur": 2.6, "icone": "horloge", "valeur": 30, "unite": " h",
  "label": "par semaine", "sous": ["3 à 4 jours de repos"], "temps": [302.2]},
 {"type": "checks", "seg": "m09", "at": 398.2, "dur": 4.1, "titre": "CE QUI FAIT LA DIFFÉRENCE",
  "lignes": [["Un centre privé", True], ["Une méthode clé en main", True]], "temps": [398.4, 399.3]},
]
def fabrique(nom, dst):
    ins, f = [], []
    for i, (s, a, b, cx) in enumerate(P[nom]):
        ins += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", SRC[s]]
        x = int(min(max(cx * 1920 - 304, 0), 1920 - 608))
        f.append(f"[{i}:v]crop=608:1080:{x}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,fps=30,setsar=1,setpts=PTS-STARTPTS[v{i}]")
    n = len(P[nom]); f.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[o]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "15",
                    "-g", "15", "-keyint_min", "15", "-sc_threshold", "0", "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst], check=True)
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst], capture_output=True, text=True).stdout)
p = "videos/temoignage-mourad"; e = json.load(open(p + "/edl.json")); S = {s["id"]: s for s in e["segments"]}
os.makedirs(p + "/assets/broll", exist_ok=True); br = []
for k, (seg, at, nom) in enumerate(PLAN):
    rel = f"assets/broll/c{k:02d}.mp4"; d = fabrique(nom, p + "/" + rel); s = S[seg]
    br.append({"src": rel, "seg": seg, "at": at, "dur": round(min(d - 0.12, s["out"] - at - 0.35), 2), "offset": 0, "plan": nom})
e["broll"] = br; e["schemas"] = SCHEMAS; e["sch_plein"] = True
json.dump(e, open(p + "/edl.json", "w"), ensure_ascii=False, indent=1)
print([(b["seg"], b["plan"], b["dur"]) for b in br])
