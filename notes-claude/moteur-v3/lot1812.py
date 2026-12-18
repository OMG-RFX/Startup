# Lot RepFix 46-47 (18/12) : voix ElevenLabs encore ABSENTE de la session programmée
# -> règle pm : 2 TikTok en simulation A vs B.
# Améliorations du jour (bilan 17/12) :
#  1. accroche raccourcie à 1,3 s (44 : 2,7 s vus seulement, l'accroche cachait la simulation 2 s)
#  2. simulation qui démarre dès 0,8 s (mouvement visible tout de suite)
#  3. thèmes « habitude du spectateur » jamais traités : fréquence par muscle, séance matin vs soir
import sys
from engine import LIME, RED
from lot2811 import ORANGE
from lot1712 import simulation2

SIM = {
    46: dict(dur=16.5, t_hook=1.3, t_sim=0.8, a="1×", b="2×", hook=["TU FAIS CHAQUE MUSCLE", "1 FOIS PAR SEMAINE ?"],
             question="Même nombre de séries par semaine. Qui grossit le plus ?",
             tempo=[(1.0, 1.2), (0.9, 1.1)], labels=["1 fois / semaine", "2 fois / semaine"], weeks=12, droop=[0, 0],
             bars=[("Muscle", 0.62, 0.84), ("Force", 0.7, 0.8), ("Courbatures", 0.9, 0.5)],
             verdict="2 FOIS PAR SEMAINE GAGNE", verdict2="Coupe tes séries en 2 séances par muscle.",
             source="Méta-analyse Schoenfeld et al., 2016 (Sports Med)",
             cta_extra="Tu fais quel split ?"),
    47: dict(dur=16.5, t_hook=1.3, t_sim=0.8, a="MATIN", b="SOIR", colA=ORANGE, colB=LIME, hook=["TU CROIS QUE LA SALLE", "LE MATIN, C'EST MIEUX ?"],
             question="Même programme, 24 semaines. Qui prend le plus ?",
             tempo=[(1.0, 1.2), (1.0, 1.2)], labels=["séance le matin", "séance le soir"], weeks=24, droop=[0, 0],
             bars=[("Muscle", 0.8, 0.84), ("Force", 0.76, 0.82), ("Régularité", 0.9, 0.9)],
             verdict="LE BON HORAIRE ? CELUI QUE TU TIENS", verdict2="Le soir, un poil plus fort. Mais la régularité gagne.",
             source="Küüsmaa et al., 2016 (Eur J Appl Physiol)",
             cta_extra="Team MATIN ou team SOIR ?"),
}

if __name__ == "__main__":
    n = int(sys.argv[1]); simulation2(n, SIM[n])
