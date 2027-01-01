# Banque de formats viraux (RepFix + Oh My Glow)

Créée le 25/11/2026 (Cloud), à partir du TikTok envoyé par pm + veille des formats qui marchent en ce moment.
À enrichir : chaque nouveau format trouvé = une nouvelle fiche en bas (avec la date et le lien d'origine).

Rappels : Oh My Glow, on ne crée rien → les idées OMG sont des **suggestions pour Jean** (et pour ses carrousels). RepFix : on fabrique (moteur v3 cloud ou Swift Mac). On ne fait jamais d'US.

---

## Règle de rotation (pm, 25/11)

1. **Jamais 2 fois le même format d'affilée** sur un même compte TikTok dans la journée. Sur les 5 TikTok du jour : au moins **3 formats différents**.
2. Chaque nouveau lot RepFix de 5 vidéos = **au moins 3 formats** de cette banque (pas 5 fois « erreur / solution »).
3. **Veille chaque semaine** : trouver au moins 1 nouveau format viral (liens de pm, Process `list_tiktok_formats`, comptes fitness / self-care qui explosent) et l'ajouter ici.
4. Noter le format de chaque vidéo dans `ETAT.md` (colonne ou mention « format : … ») pour savoir lequel marche le mieux.
5. Toujours garder : accroche sur **l'habitude du spectateur** (6x plus de vues), CTA « écris REP / GLOW ».

## Pourquoi la rétention est faible (5,8 s en moyenne sur TikTok RepFix) et ce qu'on change

- La 1re image doit déjà montrer le **conflit visuel** (deux options, une erreur visible), pas un titre.
- Vidéos plus **courtes** : 12-20 s. Une vidéo de 20 s regardée 2 fois vaut mieux qu'une vidéo de 45 s lâchée à 6 s.
- Une **question** posée tout de suite (« lequel gagne ? ») : on reste pour la réponse.
- La fin doit **reboucler** sur le début (boucle) : TikTok compte les revisionnages.
- Chiffres et barres qui bougent à l'écran : l'œil suit le mouvement.

---

## 1. Simulation « A vs B » animée (le TikTok envoyé par pm)

**Source** : @visionownitknow, « Slow vs fast reps: which wins? » (8/11/2026). 20 s, ~98 K j'aime, **18 K enregistrements, 7,9 K partages** (énorme ratio : les gens le gardent et l'envoient).

**Comment c'est fait**
- Fond noir, titre en 2 couleurs : « **Slow** vs **fast**. » (bleu vs orange) + sous-titre « On the bicep curl, which wins? ».
- Deux bonshommes bâtons blancs, chacun sous un projecteur (cône de lumière), qui font le mouvement en même temps à 2 vitesses (« 4 s up · 4 s down » vs « 1 s up · 1 s down »). Le muscle qui travaille s'allume en couleur.
- Un compteur « **Week 1 of 8** » qui avance, et en bas des **barres de stats** qui montent pour chacun (Time under tension, Muscle, Power).
- Fin : le verdict (« même croissance musculaire, bonus différents »). Pas de voix, juste un son, du texte très court. Tout est lisible sans le son.

**Pourquoi ça marche** : question « qui gagne ? » dès la 1re seconde ; on reste jusqu'à la semaine 8 pour voir le résultat ; c'est un jeu de pronostic (les gens commentent leur camp) ; l'info est utile → enregistrée.

**RepFix (on peut le fabriquer : animation Python/ffmpeg du moteur v3 ou Swift)**
- Lent vs rapide (version FR, notre angle : « tu fais tes reps trop vite ? »).
- 3 séances vs 5 séances par semaine, semaine 1 → 12.
- Dormir 6 h vs 8 h : barres « récup », « force », « muscle ».
- Machine vs poids libre ; échec à chaque série vs 2 reps en réserve ; 1 série lourde vs 3 séries moyennes.
- Fin : « Écris REP, l'appli te dit lequel choisir pour TOI. »

**Oh My Glow (idée pour Jean)**
- « Routine 10 étapes vs routine 3 étapes », semaine 1 → 8 : barres « régularité », « temps perdu », « motivation » (la routine courte gagne parce qu'on la tient).
- « 0,5 L vs 2 L d'eau par jour » ; « téléphone au lit vs livre au lit » (barre sommeil).
- Deux silhouettes stylisées (pas de vraies photos), couleurs de la marque.

---

## 2. POV + son tendance (sans voix)

**Pourquoi** : identification immédiate, rapide à faire, et c'est le format où le **son tendance** compte → parfait en **carrousel TikTok publié à la main** par pm (il choisit le son).
- **RepFix** : « POV : tu fais 45 min de biceps et 0 min de jambes », « POV : ton pote te regarde faire ton squat ». Dernière image : l'erreur corrigée + « écris REP ».
- **OMG** : « POV : tu as acheté 12 sérums et tu n'en utilises aucun », « POV : lundi tu commences ta routine (encore) ».

## 3. Note iPhone (carrousel)

**Pourquoi** : ressemble à une confidence, pas à une pub. Très enregistré.
- **RepFix** : « Ce que j'aurais aimé savoir à ma 1re année de salle » (7 points courts, l'appli glissée au point 5).
- **OMG** : « Mes règles glow-up qui tiennent même en période de partiels ».
- Fabrication : fond Notes (clair ou sombre), texte brut, petites imperfections autorisées. Facile avec `carrousel.py`.

## 4. Tier list (carrousel ou vidéo)

**Pourquoi** : désaccord = commentaires.
- **RepFix** : tier list des exercices pecs (S : développé incliné haltères… D : pec deck en ego lifting) ; tier list des compléments (créatine en S, « brûle-graisse » en D).
- **OMG** : tier list des habitudes du soir ; tier list des erreurs de skincare.
- Astuce : mettre un élément discutable en S.

## 5. Vrai ou faux ? (mythe / vérité avec minuteur)

**Pourquoi** : le spectateur répond dans sa tête avant la réponse (3 s de minuteur) → il reste et revoit.
- **RepFix** : « Les courbatures = la séance a marché : vrai ou faux ? », « Il faut manger toutes les 3 h ». 4-5 affirmations, 15-20 s.
- **OMG** : « Boire de l'eau suffit pour la peau : vrai ou faux ? », « Il faut changer de routine tous les mois ».

## 6. « Arrête la vidéo sur… » / choisis ton profil

**Pourquoi** : le jeu oblige à revoir la vidéo (revisionnages) et à commenter son résultat.
- **RepFix** : des programmes qui défilent vite → « arrête la vidéo, c'est ta séance de demain ». Ou « choisis ton problème : 1, 2 ou 3 » puis la correction de chacun.
- **OMG** : « arrête la vidéo sur une couleur : c'est ta tenue de demain » (l'onglet tenues de l'appli).

## 7. Vue « rayons X » : le muscle qui travaille

**Pourquoi** : visuel inédit, éducatif, enregistré. Colle à l'envie de pm d'apprendre l'anatomie.
- **RepFix** : silhouette + muscle qui s'allume pendant le mouvement ; montrer qu'en changeant un détail (coudes, prise, inclinaison) c'est un autre muscle qui s'allume. « Tu crois travailler tes pecs, en fait c'est tes épaules. »
- **OMG** : pas adapté tel quel → variante « carte du visage » (zones peau / habitudes) pour Jean.

## 8. Faux texto / conversation

**Pourquoi** : on lit les bulles une par une, la rétention est forte, ça fait rire.
- **RepFix** : conversation « mon pote vs moi » : « je fais 2 h de salle par jour » / « et tes jambes ? » / « … » → chute + REP.
- **OMG** : conversation entre copines sur la routine abandonnée le mercredi.

## 9. « Semaine 1 vs semaine 8 » / défi suivi

**Pourquoi** : une fin promise, on reste pour le résultat, et ça devient une série (on revient voir l'épisode suivant).
- **RepFix** : « Je corrige mon squat pendant 8 semaines » (épisodes courts, un détail par épisode). Pas de fausses promesses de transformation.
- **OMG** : « 7 jours de la même routine de 3 étapes » (Jean filme ou carrousel jour par jour).

## 10. Réponse à un commentaire

**Pourquoi** : chaque commentaire devient une vidéo, et TikTok la montre à ceux qui ont vu la 1re.
- **Les deux comptes** : prendre les vraies questions sous nos vidéos (pm envoie une capture) → une vidéo réponse avec la bulle du commentaire en haut.

---

## 11. Tuto long illustré « style manga » (2e TikTok de pm, 25/11)

**Source** : @naughty_gamer02 (KAIZO), « How To Force Your Arms To Look Big Without Flexing ». **3 min 08**, ~162 K j'aime, **81 K enregistrements** (1 vue sur 2 qui like enregistre !), 6,4 K partages.

**Comment c'est fait**
- Fond noir, **titre fixe en haut** toute la vidéo (bandeau blanc, texte noir) : la promesse reste visible, on sait pourquoi on regarde.
- Personnage **dessiné style manga / anime** (noir et blanc), qui fait chaque exercice ; le **muscle visé s'allume en bleu** avec une flèche.
- Étiquettes à côté : nom de l'exercice (« HAMMER CURLS », « preacher curl »), nombre de reps (« 12 REPS » en vert).
- Voix off + sous-titres mot par mot au centre. Un exercice après l'autre, chacun expliqué (quel muscle, pourquoi).

**Pourquoi ça marche** : promesse d'**apparence** (« des bras qui ont l'air gros sans contracter ») = désir fort ; c'est un vrai programme complet → on l'enregistre pour la salle ; format long (> 1 min) que TikTok pousse en ce moment ; le dessin manga parle à la cible 16-25 ans.

**RepFix** (fabricable : illustrations générées + moteur v3, voix Hugo)
- « Comment avoir des épaules larges en t-shirt » (deltoïde latéral qui s'allume), « Comment avoir l'air plus grand : le dos », « Des avant-bras qui se voient ». Titre fixe en haut, 4-5 exercices, reps affichées, muscle en vert citron #B6FF3B (notre couleur) au lieu du bleu.
- Version courte 30-45 s pour tester d'abord (notre rétention est faible), puis une version longue 1 min 30 si ça prend.

**Oh My Glow (idée pour Jean)** : même principe en dessin « soft girl » : « Comment avoir l'air reposée même après une nuit courte », étapes une par une avec la zone concernée qui s'illumine et un titre fixe en haut.

---

## Fiches à ajouter (veille)

Format : `### NN. Nom (date, lien d'origine)` + pourquoi + idée RepFix + idée OMG.

### 12. « Ce que tu crois / la réalité » (écran partagé) et checklist à cocher (16/12, veille + stats Buffer)

**Pourquoi** : en 2026 les accroches « arrête de… / stop doing » et la correction d'une croyance retiennent mieux qu'un « comment faire » (sources : blitzcutai.com, vidiq.com, dev.to « Hook Engineering 2026 »). La checklist pousse à **enregistrer** (signal fort sur TikTok et Insta). Testés pour la 1re fois le 16/12 (repfix-41, repfix-42).
- **Croyance / réalité** : en haut « CE QUE TU CROIS » (rouge, barré), en bas « LA RÉALITÉ » (vert citron), 3 paires. Moteur : `moteur-v3/lot1612.py` (fonction `croyance`).
- **Checklist** : fond clair, 6 cases qui se cochent une à une + « Combien de cases tu coches ? » en CTA. Moteur : `lot1612.py` (fonction `checklist`).
- **OMG (idée pour Jean)** : « Ce que tu crois sur ta peau / la réalité » ; « Checklist routine du soir : 6 cases ».

---

## 12. Simulation A vs B + accroche « habitude » en surimpression (17/12/2026)

**Source** : croisement de nos stats (simulation A vs B = meilleure rétention TikTok sans voix, 5,8-7,5 s vus) et des données virlo.ai (accroche question / « état avant » en 1re image = meilleur taux de percée).
**Comment** : la simulation tourne dès la 1re image, mais pendant 2 s un gros encadré rouge pose la question sur l'HABITUDE du spectateur (« TU FAIS 1 SEULE SÉRIE PAR EXO ? »), puis disparaît. Bandeau « TON PRONO ? DIS-LE EN COMMENTAIRE » pendant la simulation, verdict sourcé (étude), CTA. 16,5 s.
**Moteur** : `notes-claude/moteur-v3/lot1712.py` (`simulation2`). Lot 44-45.
**OMG (idée pour Jean)** : « Tu te démaquilles à l'eau ? » en surimpression sur une simulation « eau seule vs huile + gel » (barres éclat / pores / irritation).

---

## 13. Métaphore qui bascule (01/01/2027, refs envoyées par pm)

**Sources** : @sans.limites_1 « goutte d'eau » (78 s, 2,1 M vues, 26,9 k partages) ; @les_non.dits « Un rat tomba dans un bocal de riz » (45 s, 980 k vues, 11,3 k partages, pm : niveau de finition à viser) ; @cestbrutal « Tout revient ».
**Recette** : un phénomène réel, logique ou satisfaisant, ou une petite histoire illustrée (le rat qui mange le riz, la goutte qui creuse la pierre) → un compteur ou une montée (« à chaque repas, le niveau baissait ») → bascule « Et toi, tu fais peut-être exactement la même chose » → la notion avec son nom (« en psychologie, c'est le biais du présent ») → une phrase de fin qui boucle sur le début (« Sors du bocal tant que tu peux encore sauter »).
**Image** (rat, mesuré image par image) : AUCUNE coupe franche en 45 s, un seul décor illustré en 2D plate (cabane, fenêtre avec lune, bocal) où la caméra zoome, tourne et passe en vue de dessus ; un mot à l'écran à la fois, en majuscules blanches, le mot clé en rouge ; lumière et couleur qui changent avec l'émotion (chaud → sombre → rouge « PIÉGÉ ») ; voix posée.
**RepFix** : la bascule mène à une erreur de muscu réelle et sourcée (surcharge progressive, technique répétée, régularité). Toujours vérifier que la métaphore est vraie (rejetés : le bambou chinois = mythe ; le pliage de papier = laisse croire que le muscle pousse de façon exponentielle). 1er test : Sport2fou 02/01 18h45.
**OMG (idée pour Jean)** : « La fleur qu'on arrose trop » → routine peau trop chargée.

## 14. Accroche choc + métaphore courte (« 1 degré », 02/01/2027)

**Pourquoi** : pm 01/01 « le hook est très important, il faut choquer ». Un fait vrai et surprenant, écrit en GRAND dès l'image 0, avant toute explication.
**Comment** : titre choc dès l'image 0 (« Un avion se trompe d'1 seul degré… ET RATE PARIS DE 100 KM ») → la preuve animée (globe, vraie trajectoire Miami → Paris, 7 361 km, 1° = 102 km, calcul orthodromique) → transition où la ligne de vol devient la trajectoire de la barre au squat → « quelques cm, répétés 100 séances, deviennent ta technique » (compteur REP puis SÉANCE 1 → 100, traces qui se gravent) → vrai écran d'analyse de l'appli. 20 s, voix Sid.
**Fichiers** : media/repfix-jeu-02-1-degre.mp4 ; sources /mnt/project-files/repfix-videos/accroche-1-degre/source/ (index.html canvas, routes.json, dots.json, track.json, words.json). Environ 3 h de travail.
**Variantes** : 1 cm de décalage à la pose d'un rail = train qui déraille ; 1 % de mieux par jour pendant 1 an ; intérêts composés → 1 rep de plus par semaine.

## 15. Ordre au spectateur + minuteur (01/01/2027)

**Source** : @troiscoups.fr « Coupez le son. Allez-y, on attend » (215 k vues, 33,9 k likes).
**Comment** : la 1re seconde donne un ordre au spectateur et un minuteur tourne pendant qu'il le fait (« Lève-toi. Fais 1 squat. Allez, on attend… 0:03 »), puis la vidéo enchaîne comme s'il l'avait fait. Se combine avec le format jeu « fais-le avec ton téléphone ».

## 16. Fait calme → voix énervée (« astronaute », 01/01/2027, demande de pm)

**Idée (pm)** : « un vrai fait tout expliqué, et là d'un coup grosse voix énervée avec grosse musique qui dit fais ça, fais ça, fais ça ». But : choquer, faire réagir, faire s'abonner, tant que l'appli n'est pas sortie.
**Structure (34 s)** : 0-6 s accroche choc écrite dès l'image 0 (« 11 JOURS DANS L'ESPACE / −20 % DE MUSCLE » + source) → 6-18 s le fait expliqué calmement, mot par mot, avec des visuels qui montrent le mécanisme (mannequin 3D, muscles qui passent du vert au rouge, fibres qui cassent une à une) → 18-19,3 s « ET TOI ? » sur noir, silence puis montée → 19,3 s DROP : voix énervée + phonk + impact, mots qui claquent (rouge = reproche, vert citron = ordre), mannequin qui squatte vite, rouge puis vert sur « construire » → 31-34 s écran de l'appli + phrase de fin calme → retour à l'image 0 (boucle).
**Technique** : 2 voix Sid séparées (balises ElevenLabs [calm…] / [shouting, angry, intense]) ; voix énervée pitch 0.93 + EQ + compresseur + petite salle ; ambiance calme synthétisée (numpy, rien d'IA) ; phonk calée pour que son 1er gros temps tombe sur le drop ; ducking de la musique sous la voix (sinon les ordres ne se comprennent plus) ; impact 30 ms AVANT le 1er mot, pas dessus (sinon il mange la consonne). Rendu canvas image par image (`choc-astronaute/source/index.html`, `mix/mix.py`).
**Règle** : le fait ET les ordres doivent être sourcés (ici Agence spatiale canadienne ; ACSM 2009 ; OMS 2020). Pas de mythe (charbon → diamant écarté).
**Statut** : test Sport2fou 02/01 18h45. Décision le lendemain selon la règle (> ~750 vues ou 50 % regardés → décliner : autres faits « le corps s'adapte » : alitement, plâtre, sédentarité, etc.).

## Méthode « image par image » (tuto @troiscoups.fr envoyé par pm le 01/01)

Avant de créer : télécharger la vidéo modèle (yt-dlp), la démonter image par image (planche 1 image/s, coupes avec `select='gt(scene,0.28)'`, transcription faster-whisper avec les temps) : mouvements de caméra, raccords, instant où chaque mot arrive, éléments à l'écran. Puis écrire la voix (ElevenLabs), placer chaque mot sur la voix, construire, et corriger en plusieurs passes (« la 1re version ne sera pas parfaite, tu dis ce qui ne va pas et il corrige »). Autres idées du tuto : accroche qui parle d'elle-même (« Il y a 15 s, tu ne connaissais pas ma voix. Maintenant tu attends ma prochaine phrase »), texte mot par mot avec les mots clés en couleur, éléments d'interface comme visuels.
