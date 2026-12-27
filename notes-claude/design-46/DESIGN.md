# RepFix : design du build 46

Demande de pm (27/12, 21h03 à 21h07) : le formulaire de départ et toute l'appli au niveau de finition des vidéos envoyées (appli Logr), avec l'aide de Process. On s'inspire de la finition, on ne copie ni textes, ni images, ni mise en page d'un concurrent.

Images de référence : `maquettes-12-ecrans.jpg` et `01-…jpg` à `12-…jpg`. Les valeurs dans les maquettes (Alex, 71,5 kg, 1 640 kcal…) sont des exemples.

## Règle de couleur
- Vert `#B6FF3B` = le muscle qui travaille et l'action suivante. Rien d'autre : plus de contour vert ni de lueur autour des cartes.
- Choix sélectionné = carte crème `#F2F1EC`, texte `#0B0B0F`, pastille noire avec coche verte.
- Fond `#0B0B0F` avec une lumière douce en haut (`#22252F` vers transparent, 46 % de la hauteur).
- Carte : dégradé `#20222A` vers `#16171C`, bord blanc 6 %, rayon 24. Texte secondaire `#A6A8B2`, jamais sous 13 pt.
- Orange `#FF6A0A` = douleur, attention. Rien d'autre.

## Typographie
- Titres et chiffres : Archivo variable (`polices/`, licence OFL à mettre dans les mentions), graisse 800, largeur 110, interlettrage -2,5 %. Phrase normale, pas de capitales. Titre de question 31 pt, titre de page 31, titre de carte 20, chiffre clé 27 à 104.
- Texte : police système. Fini le serif et la puce devant les questions.
- Tout suit la taille de texte de l'iPhone (`relativeTo:`).

## Composants communs (à créer une fois, puis utiliser partout)
1. `FondRepFix`, `CarteRepFix(selection:)`, `BoutonPrincipal` (58 pt, pilule verte ; gris `#22242C` tant qu'il manque une réponse), `BoutonSecondaire`, `ChampCoach`.
2. `BarreDeCharge` : la progression du questionnaire est une barre qu'on charge. Trait vert, trois disques en bout (14, 22, 30 pt), léger choc haptique à chaque étape.
3. `CarteZone` : nom en haut à gauche, écorché en bas à droite.
4. `Reglette` haptique pour taille et poids (kg/lb, cm/ft), avec saisie au clavier possible.
5. `BarreOnglets` : garder les onglets actuels, seule l'apparence change.

## Écrans
1. Bienvenue : figure plein écran, promesse, un bouton.
2. Questionnaire : UNE question par écran, passage glissé 0,35 s, retour possible sans rien perdre, « Passer » quand la réponse est facultative. Même contenu et mêmes données qu'aujourd'hui, seule la présentation change. La maison est le premier choix.
3. Matériel à la maison : images des objets réels, liste complète qui défile.
4. Muscles, douleurs : grilles avec `images/zone-*.png` et `images/douleur-*.png`.
5. Construction de la semaine : les lignes cochées sont les VRAIES réponses et les vraies étapes du calcul. Pas de faux pourcentage, pas de faux compteur d'utilisateurs, pas d'attente inventée.
6. Engagement : appui long, le vert monte sous le doigt, haptique qui augmente, version simple si « Réduire les animations » est actif. Garder l'engagement actuel (signature) comme autre moyen pour VoiceOver.
7. Accueil : semaine en 7 cases, séance du jour avec la figure du premier exercice, Démarrer, champ coach, filmer, repas.
8. Séance guidée : exercice en 3D en grand, un seul gros chiffre, un seul gros bouton.
9. Progrès : corps face et dos, muscles travaillés cette semaine éclairés selon les séries, puis barres.
10. Abonnements : trois cartes, prix et quantités lisibles, « puis 16,99 € » à côté du premier mois, Restaurer, conditions et confidentialité visibles. Prix lus dans StoreKit, jamais écrits en dur. Pas de roue, pas de prix barré, pas de compte à rebours.
11. Pubs Premium : voir `PUBS-PREMIUM.md` et `pubs-premium.jpg`.
12. Toutes les autres pages (programme, analyse, repas, profil, boutique, entre amis, réglages, fiches) passent aux mêmes composants. Une page = un sujet, l'action principale visible sans défiler.

## Modèles Process à regarder pour la mécanique (jamais l'habillage)
`process-onboarding-data` (réglette), `process-program-creation` (construction), `v2-onboarding-hold` (appui long), `v2-flow-body` (corps qui tourne et liste liée), `process-program-calendar` (semaine), `process-streak-page` (série de jours), `v2-flow-connect` (demande Apple Santé), `moneymaker-notification-ask` (demande de notifications).

## Ce qui ne doit pas casser
- Aucune donnée, aucun calcul, aucun appel IA ne change : présentation seulement.
- Tests : iPhone SE (375 pt) et grand modèle, français et anglais, texte à la plus grande taille, VoiceOver, « Réduire les animations », limite mémoire iPhone (images réduites à la taille affichée, chargées à la demande : c'est ce qui avait fait planter les builds 29 à 31).
- Capture avant et après de CHAQUE écran, regardée une par une.
- Contraste du texte : 4,5 au minimum.

## Refaire ou ajouter des images
`zones.html`, `hero.html` (à placer dans `web/` du dépôt talktofit-3d-exercises, licence MIT), `z.cjs`, `z1.json` (réglages de chaque vue), `maquettes.py`.
