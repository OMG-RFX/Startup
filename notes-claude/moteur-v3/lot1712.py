# Lot RepFix 44-45 (17/12) : outil voix ElevenLabs encore ABSENT de la session programmée
# -> règle pm : 2 TikTok seulement, format simulation A vs B (meilleure rétention sans voix).
# Améliorations du jour (bilan 16/12) :
#  1. accroche « habitude du spectateur » écrite en GROS dès la 1re image, par-dessus la simulation qui bouge déjà
#  2. plus court : 16,5 s (au lieu de 19 s), verdict à 10,8 s
#  3. bandeau « fais ton prono » pendant la simulation (incite à commenter)
# 44 simulation 1 série vs 3 séries par exo · 45 simulation lourd vs léger
# Usage : python3 lot1712.py 44 -> v44_video.mp4 (son ajouté par mix_muet.sh)
import sys
from PIL import Image, ImageDraw
from engine import W, H, FPS, LIME, RED, text_img, paste_c, rrect, ease, pop
from lot2811 import DARK, WHITE, ORANGE, MID, out_pipe, progress, lines_c, cta, stick_curl, curl_phase

def simulation2(n, cfg):
    dur = cfg["dur"]; p = out_pipe(f"v{n}_video.mp4")
    A, B = cfg.get("colA", LIME), cfg.get("colB", ORANGE)
    T_HOOK, T_SIM, T_VERD, T_CTA = cfg.get("t_hook", 2.0), cfg.get("t_sim", 2.2), 10.8, 13.8
    for fi in range(int(dur * FPS)):
        t = fi / FPS
        im = Image.new("RGBA", (W, H), DARK + (255,)); d = ImageDraw.Draw(im)
        progress(d, t, dur, True)
        if t >= T_CTA:
            cta(im, d, t, T_CTA, True, cfg["cta_extra"]); p.stdin.write(im.convert("RGB").tobytes()); continue
        fs = cfg.get("title_size", 110)
        ta = text_img(cfg["a"], fs, A, 0.84); tv = text_img(" vs ", int(fs * 0.75), WHITE, 0.84); tb = text_img(cfg["b"], fs, B, 0.84)
        tot = ta.width + tv.width + tb.width; x = W / 2 - tot / 2
        for img in (ta, tv, tb):
            im.alpha_composite(img, (int(x), int(150 - img.height / 2))); x += img.width
        qi_ = text_img(cfg["question"], 56, WHITE, 0.9, bold=False)
        if qi_.width > 1000: qi_ = qi_.resize((1000, int(qi_.height * 1000 / qi_.width)), Image.LANCZOS)
        paste_c(im, qi_, W / 2, 260)
        for cx in (290, 790):
            cone = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(cone)
            cd.polygon(((cx - 40, 330), (cx + 40, 330), (cx + 230, 1060), (cx - 230, 1060)), fill=(255, 255, 255, 22))
            cd.ellipse((cx - 230, 1030, cx + 230, 1090), fill=(255, 255, 255, 30))
            im.alpha_composite(cone)
        for k, (cx, col) in enumerate(((290, A), (790, B))):
            up, down = cfg["tempo"][k]
            ph = curl_phase(t + k * 0.3, up, down)
            stick_curl(d, cx, 1050, ph, WHITE, col, 0.35 + 0.65 * ph, droop=cfg.get("droop", [0, 0])[k], s=1.0)
            paste_c(im, text_img(cfg["labels"][k], 46, col, 0.9), cx, 1130)
        prog = ease((t - T_SIM) / (T_VERD - T_SIM - 0.6)) if t > T_SIM else 0.0
        week = 1 + int(round(prog * (cfg["weeks"] - 1)))
        wk = text_img(f"SEMAINE {week} / {cfg['weeks']}", 64, DARK, 0.9)
        rrect(d, (W / 2 - wk.width / 2 - 40, 1205, W / 2 + wk.width / 2 + 40, 1295), 45, WHITE)
        paste_c(im, wk, W / 2, 1250)
        for j, (name, va, vb) in enumerate(cfg["bars"]):
            y = 1360 + j * 135
            paste_c(im, text_img(name.upper(), 40, (180, 180, 190), 0.9), W / 2, y)
            for k, (v, col) in enumerate(((va, A), (vb, B))):
                x0 = 80 if k == 0 else 560; bw = 440
                rrect(d, (x0, y + 32, x0 + bw, y + 72), 20, MID)
                fill = int(bw * v * prog)
                if fill > 24: rrect(d, (x0, y + 32, x0 + fill, y + 72), 20, col)
        # bandeau « prono » pendant la simulation
        if T_SIM + 0.6 < t < T_VERD:
            pr = text_img("TON PRONO ? DIS-LE EN COMMENTAIRE", 44, DARK, 0.9)
            rrect(d, (W / 2 - pr.width / 2 - 30, 360, W / 2 + pr.width / 2 + 30, 430), 35, WHITE)
            paste_c(im, pr, W / 2, 395, pop(t, T_SIM + 0.6, 0.2))
        # accroche habitude en GROS dès la 1re image (la simulation bouge déjà derrière)
        if t < T_HOOK + 0.35:
            a = 1.0 if t < T_HOOK else 1 - ease((t - T_HOOK) / 0.35)
            ov = Image.new("RGBA", (W, H), (11, 11, 15, int(150 * a))); im.alpha_composite(ov); d = ImageDraw.Draw(im)
            lines = cfg["hook"]
            hh = 150 * len(lines) + 60
            y0 = 700 - hh / 2
            box = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
            bd.rounded_rectangle((60, y0, W - 60, y0 + hh), 40, fill=RED + (int(255 * a),))
            im.alpha_composite(box)
            sc = 1.0 if t > 0.18 else pop(t, 0, 0.18)
            for i, ln in enumerate(lines):
                ti = text_img(ln, 120, WHITE, 0.84)
                if ti.width > W - 180: ti = ti.resize((W - 180, int(ti.height * (W - 180) / ti.width)), Image.LANCZOS)
                if a < 1: ti.putalpha(ti.getchannel("A").point(lambda v: int(v * a)))
                paste_c(im, ti, W / 2, y0 + 105 + i * 150, sc)
            d = ImageDraw.Draw(im)
        if t >= T_VERD:
            a = ease((t - T_VERD) / 0.3)
            ov = Image.new("RGBA", (W, H), (11, 11, 15, int(250 * a))); im.alpha_composite(ov); d = ImageDraw.Draw(im)
            sc = pop(t, T_VERD, 0.25)
            lab = text_img("VERDICT", 66, DARK, 0.9)
            rrect(d, (W / 2 - lab.width / 2 - 45, 560, W / 2 + lab.width / 2 + 45, 660), 50, LIME)
            paste_c(im, lab, W / 2, 610)
            lines_c(im, cfg["verdict"], 92, WHITE, 860, sc=sc)
            if t > T_VERD + 1.0:
                lines_c(im, cfg["verdict2"], 62, LIME, 1180, sc=pop(t, T_VERD + 1.0))
            paste_c(im, text_img(cfg["source"], 34, (130, 130, 140), 0.9, bold=False), W / 2, 1420)
        paste_c(im, text_img("REPFIX", 46, (120, 120, 130), 0.9), W / 2, 1830)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

SIM = {
    44: dict(dur=16.5, a="1 SÉRIE", b="3 SÉRIES", hook=["TU FAIS 1 SEULE", "SÉRIE PAR EXO ?"],
             question="Même exo, même charge. Qui a le plus de muscle ?",
             tempo=[(1.0, 1.2), (1.0, 1.2)], labels=["1 série / exo", "3 séries / exo"], weeks=12, droop=[0, 0],
             bars=[("Muscle", 0.48, 0.86), ("Force", 0.6, 0.82), ("Temps par séance", 0.35, 0.7)],
             verdict="PLUS DE SÉRIES = PLUS DE MUSCLE", verdict2="Vise ~10 séries dures par muscle et par semaine.",
             source="Méta-analyse Schoenfeld et al., 2017 (J Sports Sci)",
             cta_extra="Tu fais combien de séries par exo ?"),
    45: dict(dur=16.5, a="LOURD", b="LÉGER", colA=RED, colB=LIME, hook=["IL FAUT SOULEVER", "LOURD POUR GROSSIR ?"],
             question="6 reps lourdes vs 25 reps légères, près de l'échec.",
             tempo=[(1.4, 1.6), (0.55, 0.65)], labels=["6 reps lourdes", "25 reps légères"], weeks=10, droop=[0, 0],
             bars=[("Muscle", 0.82, 0.8), ("Force max", 0.9, 0.55), ("Brûlure", 0.45, 0.92)],
             verdict="MÊME MUSCLE SI TU VAS PRÈS DE L'ÉCHEC", verdict2="Le lourd donne plus de force. Le léger, plus de brûlure.",
             source="Méta-analyse Schoenfeld et al., 2017 (J Strength Cond Res)",
             cta_extra="Team LOURD ou team LÉGER ?"),
}

if __name__ == "__main__":
    n = int(sys.argv[1]); simulation2(n, SIM[n])
