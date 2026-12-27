# Pubs Premium dans l'appli (build 46)

Demande de pm (27/12, 21h19) : elles sont « un peu moches et buguées ». Référence : `pubs-premium.jpg`. Mêmes composants et couleurs que `DESIGN.md`. Les noms, dates et quantités de la maquette sont des exemples : tout vient des vraies données et de StoreKit.

## Quatre formats, pas un de plus
1. **Carte sur l'accueil** (compte gratuit) : une seule, sous la séance du jour, jamais au-dessus. Bouton gris, le vert reste à « Démarrer ». Croix de 44 pt, à côté de l'image et jamais dessus. Le bouton ouvre la page des formules.
2. **Messages épuisés** : une carte dans la conversation, pas une fenêtre par-dessus. Date réelle du retour des messages, deux choix (20 messages, formule au-dessus). Ce que la personne avait écrit reste dans le champ et part après l'achat si elle appuie sur envoyer.
3. **Vidéo filmée sans crédit** : panneau en bas, la vidéo reste visible et gardée. Choix 1 = le plus petit pack (1 vidéo), choix 2 = formule. Le bouton répète le prix du choix sélectionné. « Plus tard » ramène à la vidéo.
4. **Page entière** : seulement après la création du programme, ou quand la personne touche « Voir les formules ». Croix visible tout de suite, sans délai.

## Règles
- Le prix qui sera facturé tous les mois est le plus gros. Le premier mois à prix réduit est écrit à côté, en plus petit, et seulement si StoreKit dit que la personne y a droit.
- Formule proposée = celle au-dessus de la sienne. Gratuit : Essentiel ou Premium. Essentiel : Premium. Premium : Max. Max : seulement les packs. Abonné avec du crédit : aucune pub.
- Fermée = plus montrée pendant 7 jours sur l'accueil. Jamais deux pubs à la suite, jamais pendant une séance, un minuteur, un appel au coach ou un enregistrement.
- Ne proposer que ce qui existe, avec les vraies quantités. Pas de compte à rebours, pas de prix barré, pas de « dernière chance ».
- Achat annulé, refusé, en attente (contrôle parental) ou hors ligne : retour exact à l'écran d'avant, message court, rien de perdu.
- Prix pas encore chargés : le bouton attend, aucun prix vide ou ancien à l'écran.
- « Conditions », « Confidentialité » et « Restaurer » accessibles sur la page entière et la page des formules.

## À vérifier avant de valider
Français et anglais, iPhone SE et grand modèle, plus grand texte, VoiceOver, les 4 états (gratuit, Essentiel, Premium, Max), avec et sans crédit, hors ligne, achat annulé, achat réussi, offre du premier mois déjà utilisée.
