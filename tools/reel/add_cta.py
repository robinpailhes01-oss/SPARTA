"""Ajoute un appel à l'action sous le logo de la carte de fin d'une vidéo déjà finie (sans refaire le rendu).
Même style que engine.py (#end-cta : Montserrat 600, 30 px, espacement 0,32 em, mot clé en or, y = 1250).
La carte de fin est prolongée de --rallonge s (image figée + silence) pour laisser le temps de lire.
Usage : python3 tools/reel/add_cta.py <entrée.mp4> <sortie.mp4> "RÉSERVEZ VOTRE **BILAN FORME OFFERT**" [--rallonge 1.0]"""
import os, re, subprocess, sys, tempfile, html
from playwright.sync_api import sync_playwright
src, out, txt = sys.argv[1:4]
ral = float(sys.argv[sys.argv.index("--rallonge") + 1]) if "--rallonge" in sys.argv else 1.0
FONTS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "videos/epmsp-A-epure/assets/fonts")
e = html.escape(txt); e = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e)
page = f"""<html><head><style>
@font-face {{ font-family: M; font-weight: 600; src: url('file://{FONTS}/montserrat-latin-600-normal.woff2'); }}
@font-face {{ font-family: M; font-weight: 800; src: url('file://{FONTS}/montserrat-latin-800-normal.woff2'); }}
html, body {{ margin: 0; width: 1080px; height: 1920px; background: transparent; }}
#c {{ position: absolute; left: 0; width: 1080px; top: 1250px; text-align: center; font-family: M; font-weight: 600;
      font-size: 30px; letter-spacing: 0.32em; color: #FFFFFF; }}
#c b {{ font-weight: 800; color: #E6D3A0; }}
</style></head><body><div id="c">{e}</div></body></html>"""
tmp = tempfile.mkdtemp(); hp, png = os.path.join(tmp, "c.html"), os.path.join(tmp, "c.png")
open(hp, "w").write(page)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome", args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + hp); pg.wait_for_timeout(300); pg.screenshot(path=png, omit_background=True); b.close()
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
# début de la carte de fin = dernier passage au noir de plus d'1 s
bd = subprocess.run(["ffmpeg", "-i", src, "-vf", "blackdetect=d=1.0:pic_th=0.90:pix_th=0.12", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
t0 = float(re.findall(r"black_start:([0-9.]+)", bd)[-1]) + 0.45
tf = round(t0 + 0.5, 3)          # image figée quand le logo et l'appel sont pleinement visibles
fc = (f"[0:v]split[s1][s2];[s1]trim=0:{tf},setpts=PTS-STARTPTS,tpad=stop={round(ral*30)}:stop_mode=clone[va];"
      f"[s2]trim={tf},setpts=PTS-STARTPTS[vb];[va][vb]concat=n=2:v=1:a=0[v];"
      f"[1:v]format=rgba,fade=in:st={t0}:d=0.4:alpha=1,fade=out:st={round(dur + ral - 0.5, 3)}:d=0.45:alpha=1[c];[v][c]overlay=0:0:shortest=1[o];[0:a]apad=pad_dur={ral}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-framerate", "30", "-t", str(dur + ral), "-i", png, "-filter_complex", fc,
                "-map", "[o]", "-map", "[a]", "-shortest", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(out, "appel ajouté à", round(t0, 2), "s")
