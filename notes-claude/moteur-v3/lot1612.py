# Lot RepFix 39-43 (16/12) : formats SANS VOIX (outil voix ElevenLabs absent ce jour-là), phonk en fond.
# Stats au 16/12 : la simulation A vs B est le format sans voix qui retient le mieux sur TikTok (6,8-7,5 s vus, jusqu'à 33 likes).
# 39 simulation 3 vs 6 séances · 40 simulation 2 000 vs 8 000 pas · 43 simulation prise de masse sale vs propre
# 41 NOUVEAU format « ce que tu crois / la réalité » (écran partagé) · 42 NOUVEAU format checklist à cocher (à enregistrer)
# Usage : python3 lot1612.py 39   -> v39_video.mp4 (image seule ; le son est ajouté par mix_muet.sh)
import sys
from PIL import Image, ImageDraw
from engine import W, H, FPS, BG, INK, LIME, RED, text_img, paste_c, rrect, ease, pop, draw_x, draw_check
from lot2811 import DARK, WHITE, MID, out_pipe, progress, lines_c, cta, simulation

def croyance(n, cfg):
    """Écran partagé : à gauche ce que tu crois (rouge, barré), à droite la réalité (vert citron)."""
    T0, STEP = 2.4, 4.4
    T_CTA = T0 + STEP * len(cfg["pairs"]) + 0.4; dur = T_CTA + 2.8
    p = out_pipe(f"v{n}_video.mp4")
    for fi in range(int(dur * FPS)):
        t = fi / FPS
        im = Image.new("RGBA", (W, H), DARK + (255,)); d = ImageDraw.Draw(im)
        progress(d, t, dur, True)
        if t >= T_CTA:
            cta(im, d, t, T_CTA, True, cfg["cta_extra"]); p.stdin.write(im.convert("RGB").tobytes()); continue
        if t < T0:
            lines_c(im, cfg["hook"], 130, WHITE, 760, sc=pop(t, 0, 0.2))
            lines_c(im, cfg["sub"], 64, LIME, 1120)
        else:
            i = min(int((t - T0) // STEP), len(cfg["pairs"]) - 1); tl = t - T0 - i * STEP
            a, b = cfg["pairs"][i]
            paste_c(im, text_img(f"{i + 1}/{len(cfg['pairs'])}", 56, (170, 170, 180), 0.9), W / 2, 150)
            # moitié haute : ce que tu crois
            lab = text_img("CE QUE TU CROIS", 58, WHITE, 0.9)
            rrect(d, (W / 2 - lab.width / 2 - 40, 240, W / 2 + lab.width / 2 + 40, 330), 45, RED)
            paste_c(im, lab, W / 2, 285)
            lines_c(im, f"« {a} »", 82, WHITE, 560, maxw=900, sc=pop(t, T0 + i * STEP, 0.2))
            if tl > 1.4:
                sc = pop(t, T0 + i * STEP + 1.4, 0.2)
                draw_x(d, W - 150, 330, int(60 * sc), RED, 22)
                d.line((90, 560, int(90 + (W - 180) * ease((tl - 1.4) / 0.35)), 560), fill=RED, width=10)
            # moitié basse : la réalité
            if tl > 1.8:
                d.rectangle((0, 900, W, 1700), fill=(20, 20, 26))
                lab = text_img("LA RÉALITÉ", 58, INK, 0.9)
                rrect(d, (W / 2 - lab.width / 2 - 40, 960, W / 2 + lab.width / 2 + 40, 1050), 45, LIME)
                paste_c(im, lab, W / 2, 1005)
                lines_c(im, b, 78, LIME, 1300, maxw=920, sc=pop(t, T0 + i * STEP + 1.8, 0.22))
        paste_c(im, text_img("REPFIX", 46, (120, 120, 130), 0.9), W / 2, 1830)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

def checklist(n, cfg):
    """Checklist sur fond clair : les cases se cochent une à une (format « enregistre pour plus tard »)."""
    T0, STEP = 2.2, 1.9
    items = cfg["items"]
    T_END = T0 + STEP * len(items); T_CTA = T_END + 2.0; dur = T_CTA + 2.8
    p = out_pipe(f"v{n}_video.mp4")
    for fi in range(int(dur * FPS)):
        t = fi / FPS
        im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
        progress(d, t, dur, False)
        if t >= T_CTA:
            cta(im, d, t, T_CTA, False, cfg["cta_extra"]); p.stdin.write(im.convert("RGB").tobytes()); continue
        if t < T0:
            lines_c(im, cfg["hook"], 128, INK, 740, sc=pop(t, 0, 0.2))
            lab = text_img(cfg["sub"], 62, INK, 0.9)
            rrect(d, (W / 2 - lab.width / 2 - 40, 1080, W / 2 + lab.width / 2 + 40, 1180), 30, LIME)
            paste_c(im, lab, W / 2, 1130)
        else:
            lines_c(im, cfg["title"], 84, INK, 200)
            for j, (main, why) in enumerate(items):
                y = 390 + j * 215
                done = t >= T0 + j * STEP + 0.6
                show = t >= T0 + j * STEP
                rrect(d, (60, y, W - 60, y + 190), 30, INK if done else (226, 224, 216))
                d.rounded_rectangle((95, y + 50, 185, y + 140), 18, outline=LIME if done else (150, 150, 150), width=10)
                if done:
                    sc = pop(t, T0 + j * STEP + 0.6, 0.18)
                    draw_check(d, 140, y + 95, int(34 * sc), LIME, 14)
                if show:
                    for img_, yy_ in ((text_img(main, 58, WHITE if done else INK, 0.86), y + 30), (text_img(why, 40, (190, 190, 190) if done else (90, 90, 90), 0.9, bold=False), y + 112)):
                        if img_.width > 770: img_ = img_.resize((770, int(img_.height * 770 / img_.width)), Image.LANCZOS)
                        im.alpha_composite(img_, (220, yy_))
            if t >= T_END:
                lab = text_img(cfg["final"], 60, INK, 0.9)
                rrect(d, (W / 2 - lab.width / 2 - 40, 1700, W / 2 + lab.width / 2 + 40, 1790), 30, LIME)
                paste_c(im, lab, W / 2, 1745, pop(t, T_END, 0.2))
        if t < T_END:
            paste_c(im, text_img("REPFIX", 46, INK, 0.9), W / 2, 1830)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

SIM = {
    39: dict(dur=19.0, a="3 SÉANCES", b="6 SÉANCES", title_size=96, question="Même volume total par semaine. Qui prend le plus ?",
             tempo=[(1.0, 1.6), (0.7, 1.0)], labels=["3 séances / semaine", "6 séances / semaine"], weeks=10, droop=[0, 1],
             bars=[("Muscle", 0.82, 0.84), ("Récupération", 0.9, 0.55), ("Régularité tenue", 0.9, 0.5)],
             verdict="À VOLUME ÉGAL : QUASI LE MÊME MUSCLE", verdict2="La meilleure fréquence, c'est celle que tu tiens.",
             cta_extra="Tu t'entraînes combien de fois par semaine ?"),
    40: dict(dur=19.0, a="2 000 PAS", b="8 000 PAS", title_size=96, question="Même sèche, même muscu. Seuls les pas changent.",
             tempo=[(1.2, 1.4), (0.8, 0.9)], labels=["2 000 pas / jour", "8 000 pas / jour"], weeks=8, droop=[1, 0],
             bars=[("Gras perdu", 0.45, 0.88), ("Calories brûlées", 0.4, 0.85), ("Énergie", 0.55, 0.8)],
             verdict="EN SÈCHE, TES PAS COMPTENT PLUS QUE TON CARDIO", verdict2="Marcher = des centaines de kcal en plus, sans fatigue.",
             cta_extra="Tu fais combien de pas par jour ?"),
    43: dict(dur=19.0, a="+800 KCAL", b="+300 KCAL", title_size=96, question="Prise de masse : lequel finit le plus musclé ?",
             tempo=[(1.0, 1.0), (1.0, 1.2)], labels=["prise de masse sale", "prise de masse propre"], weeks=16,
             bars=[("Muscle", 0.8, 0.76), ("Gras pris", 0.92, 0.35), ("Sèche à faire", 0.9, 0.3)],
             verdict="PRESQUE LE MÊME MUSCLE. 3 FOIS MOINS DE GRAS.", verdict2="Un petit surplus suffit : +200 à +300 kcal.",
             cta_extra="Team SALE ou team PROPRE ?"),
}
CROY = {41: dict(hook="LES GLUCIDES LE SOIR FONT GROSSIR ?", sub="ce que tu crois vs la réalité",
                 pairs=[("Les glucides le soir, ça fait grossir", "C'est le total de la journée qui compte, pas l'heure."),
                        ("Zéro glucide pour sécher", "Garde-les : ils nourrissent tes séances."),
                        ("Le pain blanc, c'est interdit", "Aucun aliment ne fait grossir à lui seul.")],
                 cta_extra="Tu y croyais, toi ?")}
CHECK = {42: dict(hook="TA SÉANCE SERT À RIEN SI…", sub="enregistre avant ta prochaine séance",
                  title="CHECKLIST SÉANCE QUI FAIT PROGRESSER",
                  items=[("Tu notes tes charges", "sinon tu ne sais pas si tu progresses"),
                         ("+1 rep ou +1 kg vs la dernière fois", "la surcharge progressive"),
                         ("Repos de 2 à 3 min sur les gros exos", "pour garder ta force"),
                         ("1 à 3 reps avant l'échec", "assez dur pour grandir"),
                         ("Amplitude complète", "pas de demi-répétitions"),
                         ("Protéines dans les heures qui suivent", "pour récupérer")],
                  final="6/6 ? Tu vas progresser.", cta_extra="Combien de cases tu coches ?")}

if __name__ == "__main__":
    n = int(sys.argv[1])
    if n in SIM: simulation(n, SIM[n])
    elif n in CROY: croyance(n, CROY[n])
    elif n in CHECK: checklist(n, CHECK[n])
