# Prise de masse et sèche programmées (build 46)

pm, 27/12 22h03 : « pense aussi aux sèches programmées, ou dire je veux faire une prise de masse et après une sèche, ou je veux un physique sec pour telle période, et toi tu proposes […] et que l'IA s'en rappelle ». 22h04 : « et inversement, ou que prise de masse si nécessaire par rapport à tes photos ».

Maquettes : `objectif-date.jpg` (5 écrans). Les chiffres d'Alex sont des exemples.

## Avant de coder : ce qui existe déjà
Les rappels datés « sèche / prise de masse » (carte d'accueil le jour J) et le « plan sèche/prise » du dossier unique ont été codés entre le 19 et le 22/12. Les réutiliser et les compléter, pas de deuxième système à côté.

## Ce que l'utilisateur voit
1. Questionnaire : « Tu veux quel physique ? » Plus de muscle / Plus sec / Les deux, à la suite / Je ne sais pas. Remplace la question d'objectif actuelle si elle fait double emploi (ne pas rallonger le questionnaire : l'écran 2 ne s'ouvre que si une date a un sens).
2. « Sec pour quand ? » : un mois précis ou pas de date. En dessous, le point de départ estimé, avec « Changer ».
3. Le plan : courbe, phases, dates, calories, « Pourquoi cet ordre » en une phrase. En haut, trois choix toujours possibles : Conseillé, l'ordre inverse, une seule phase. « Changer les dates ».
4. Le jour du changement : carte sur l'accueil avec ce qui change vraiment. « Passer en sèche » ou « Décaler ». Rien ne change tant que l'utilisateur n'a pas touché. Notification seulement si elles sont autorisées.
5. Au coach, n'importe quand : « je pars mi-juin, je veux être sec avant ». Le coach propose le nouveau plan avec Appliquer. Même plan visible dans Programme et dans Profil.

## Comment le plan est calculé (sur le téléphone, 0 € d'IA, aussi en version gratuite)
### Point de départ
- Estimation du taux de gras : photos du corps analysées si l'utilisateur en a fait (Premium), sinon tour de taille et mesures, sinon silhouette choisie. Toujours affichée comme une estimation, modifiable. Les photos seules ne décident jamais : si les photos et les mesures se contredisent, demander.
- Aucune donnée : demander, ne pas deviner.

### Ordre conseillé
| Point de départ | Hommes | Femmes | Conseil |
|---|---|---|---|
| Plutôt sec | 14 % ou moins | 23 % ou moins | Prise de masse d'abord, puis sèche |
| Entre les deux | 15 à 20 % | 24 à 30 % | Selon le temps : assez de semaines = prise puis sèche, sinon sèche seule |
| Au-dessus | plus de 20 % | plus de 30 % | Sèche d'abord, puis prise de masse |

Seuils : tableau « Rating » de Sport Nutrition (Human Kinetics), présenté par ses auteurs comme des repères approximatifs. L'ordre est notre choix pratique, pas une vérité scientifique : écrire « conseillé », laisser l'autre ordre à un toucher.
« Prise de masse si nécessaire » : si l'utilisateur veut seulement être sec et a peu de temps, ne pas lui imposer une prise. S'il est très mince (IMC sous 18,5), pas de sèche : prise de masse proposée.

### Dates, en partant de la fin
1. Sèche : 0,5 à 1 % du poids perdu par semaine (Helms 2014), viser 0,7 % (Garthe 2011), et jamais plus de 500 kcal de déficit par jour (Murphy et Koehler 2022). La limite la plus prudente gagne.
2. Prise de masse : 0,25 à 0,5 % du poids par semaine, 5 à 20 % de calories en plus (Iraki 2019, Helms 2023). Confirmés : le bas de la fourchette.
3. Protéines : 1,6 à 2,2 g/kg en prise (Iraki 2019) ; 2,3 à 3,1 g/kg de masse maigre en sèche (Helms 2014).
4. Le temps restant avant la sèche est la prise de masse. Moins de 8 semaines : proposer une seule phase. Sèche de plus de 4 mois : la couper en deux ou proposer une date plus loin.
5. Date impossible : le dire. « En 5 semaines, tu peux viser environ 2 kg de moins. Pour le reste, il faut jusqu'au 20 août. » Jamais de plan plus agressif pour tenir la date.

### Garde-fous
- Plancher d'objectif : 11 % hommes, 18 % femmes, IMC 18,5. En dessous, l'appli ne programme pas.
- 16 et 17 ans : pas de sèche programmée ni de date. Message simple et renvoi vers un médecin ou un parent (AAP 2017 : perte de poids des ados à surveiller, pas de recherche de poids pour la performance).
- Grossesse, trouble alimentaire évoqué, maladie signalée : pas de plan de poids, conseil d'en parler à un professionnel. Garder les règles déjà en place.
- Le plancher de calories actuel de l'appli reste prioritaire.

### Pendant la phase
- Calories, macros et objectif du programme changent au moment du passage confirmé, pas avant.
- Moyenne du poids sur 7 jours comparée à la courbe : deux semaines d'écart = proposition d'ajuster, jamais en silence. Réutiliser l'ajustement hebdomadaire existant.
- La carte de changement indique ce qui bouge et ce qui ne bouge pas (les charges restent).
- Pas de pesée depuis longtemps : demander un poids avant de basculer.

## Mémoire
Une seule donnée « phases » dans le dossier unique : but, date visée, point de départ et sa source, liste des phases (type, début, fin, poids visé, calories, protéines), ordre conseillé et ordre choisi, passages confirmés ou décalés. Lue par TOUTES les IA (coach, questionnaire, photo, vidéo si utile, repas) et par le programme, les repas, l'accueil, le profil, les rappels. Sauvegardée et restaurée avec le reste. Une modification faite au coach se voit partout, et inversement.

## Preuve demandée
- Calcul testé sans IA : 12 profils (homme et femme, sec / moyen / au-dessus, 3 délais), plus 17 ans, IMC bas, date passée, date trop proche, changement d'année, kg et lb.
- Simulateur : choix au questionnaire → plan → date avancée au jour J → carte → passage → calories et programme changés → fermer, rouvrir → toujours là.
- Vraie IA : 3 conversations au plus, écrites comme pm parle (« en fait », dates vagues comme « avant l'été », changement d'avis au milieu). Vérifier le résultat final dans l'appli, pas la réponse.
- Français et anglais, iPhone SE, grand texte.

## Sources
- Helms 2014 : https://pmc.ncbi.nlm.nih.gov/articles/PMC4033492/
- Garthe 2011 : https://www.pubmed.gov/21558571/
- Murphy et Koehler 2022 : https://www.pubmed.gov/34623696/
- Iraki 2019 : https://pubmed.ncbi.nlm.nih.gov/31247944/
- Helms 2023 : https://pmc.ncbi.nlm.nih.gov/articles/PMC10620361/
- Repères de taux de gras (Human Kinetics) : https://us.humankinetics.com/blogs/excerpt/normal-ranges-of-body-weight-and-body-fat
- Photo de smartphone et taux de gras (outil spécialisé, erreur moyenne 2 points, écarts jusqu'à 5) : https://www.pubmed.gov/35768575/
- Ados (AAP 2017) : https://ncys.org/wp-content/uploads/2022/10/Promotion-of-Healthy-Weight-Control-Practices-in-Youth_AAP.pdf
