"""Ajoute aux 5 témoignages courts des plans de coupe tirés des films coaching de Lucas (Drive Coaching > MONTAGE :
PLAN COACHING ACTION = ac, Sparta small group V2 = sm). Chaque plan de coupe = 1 à 3 plans courts recadrés en 9:16.
Usage : python3 work/temoignages_broll.py"""
import json, subprocess, os
SRC = {"ac": "rushes/coaching/action1.mp4", "sm": "rushes/coaching/smallgroup.mp4"}
# (source, début, fin, centre horizontal du recadrage 0..1)
P = {
 "salleM": [("ac", 38.1, 40.2, .5)], "salleD": [("ac", 40.3, 42.9, .5)], "salleE": [("ac", 36.1, 37.9, .75)],
 "accueil": [("ac", 32.1, 33.9, .3)], "bilan": [("ac", 19.48, 20.36, .75), ("ac", 28.32, 29.32, .42)],
 "coachA": [("ac", 20.44, 21.88, .6), ("ac", 24.04, 25.0, .6)],
 "coachB": [("ac", 27.85, 28.24, .45), ("ac", 28.32, 29.32, .42)],
 "sourire": [("ac", 19.48, 20.36, .75), ("ac", 27.85, 28.24, .45)],
 "effort": [("ac", 23.16, 23.96, .42), ("ac", 25.08, 26.12, .7)],
 "materiel": [("ac", 18.36, 19.4, .5), ("ac", 26.2, 27.36, .6)],
 "groupe": [("sm", 5.52, 6.48, .55), ("sm", 9.16, 10.0, .6), ("sm", 17.36, 18.28, .4)],
 "boxe": [("sm", 4.4, 5.32, .5), ("sm", 24.88, 25.68, .55)],
 "duo": [("sm", 18.36, 19.2, .55), ("sm", 6.56, 7.88, .72)],
 "machines": [("ac", 58.24, 59.12, .5), ("ac", 24.04, 25.0, .6)],
 "boxe2": [("ac", 61.08, 62.36, .45), ("sm", 27.2, 28.12, .75)],
}
# témoignage : (morceau, décalage dans le morceau en s, plan)
PLAN = {
 "eline": [("m00", 3.6, "salleM"), ("m02", 0.9, "coachB"), ("m03", 1.0, "coachA")],
 "manon": [("m00", 4.2, "effort"), ("m03", 2.2, "groupe")],
 "lisa": [("m02", 0.3, "boxe"), ("m04", 2.0, "duo"), ("m05", 3.0, "salleD")],
 "daisy": [("m00", 4.4, "salleE"), ("m02", 1.0, "accueil"), ("m03", 0.5, "sourire"), ("m04", 1.4, "materiel")],
 "anais": [("m00", 3.5, "machines"), ("m02", 1.0, "bilan"), ("m04", 4.5, "boxe2")],
}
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
for n, plan in PLAN.items():
    p = f"videos/temoignage-{n}"; e = json.load(open(p + "/edl.json")); S = {s["id"]: s for s in e["segments"]}
    os.makedirs(p + "/assets/broll", exist_ok=True); br = []
    for k, (seg, off, nom) in enumerate(plan):
        rel = f"assets/broll/c{k:02d}.mp4"; d = fabrique(nom, p + "/" + rel); s = S[seg]
        dur = round(min(d - 0.12, s["out"] - s["in"] - off - 0.35), 2)
        br.append({"src": rel, "seg": seg, "at": round(s["in"] + off, 3), "dur": dur, "offset": 0, "plan": nom})
    e["broll"] = br; json.dump(e, open(p + "/edl.json", "w"), ensure_ascii=False, indent=1)
    print(n, [(b["seg"], b["plan"], b["dur"]) for b in br])
