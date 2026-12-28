# Séance faite et profil partagés (build 47)

pm, 28/12 19h19 : « On doit pouvoir partager les séances quand on les termine et quand on les a déjà faites, qu'on les partage à un ami et que lui voie notre profil par rapport à cette séance, par rapport à certains exercices […] qu'on puisse décider de mettre public ou privé les poids qu'on fait pour chaque exercice, notre PR et un pseudo. Donc on a un profil et qu'il soit partagé. » Puis : « une séance qui vient de se terminer ou qui est déjà passée, on puisse la partager. »

Maquette : `profil-partage.jpg` (5 écrans : le superset, partager une séance, mon profil, la séance reçue, le profil d’un ami).

## Choix
- Toujours sans serveur et sans compte : le profil voyage DANS le lien (après le `#`), comme les séances. 0 €, rien de stocké chez nous, étiquette de confidentialité inchangée.
- Conséquence à écrire dans l'appli : « Sam voit ton profil tel qu'il est au moment où tu partages. » Il se met à jour à chaque nouveau partage et à chaque séance à deux. Un profil toujours à jour demanderait un serveur : version suivante.

## 1. Partager une séance faite
- Bouton « Partager » sur l'écran « Séance faite » ET sur chaque séance passée (historique, calendrier). Même feuille dans les deux cas.
- La feuille montre ce que l'ami verra, avec deux interrupteurs : « Mes poids » et « Mon profil ». Puis « Envoyer à un ami » (lien) et « Image » (l'actuelle).
- Contenu : titre, date, durée, exercices, séries et reps, records battus, charges seulement si elles sont publiques.
- L'ami peut faire cette séance avec SES charges (les 3 choix qui existent déjà).

## 2. Mon profil (Profil > Mon profil partagé, et depuis « Entre amis »)
- Pseudo : 2 à 20 caractères, sans lien ni adresse. Proposé au premier partage, jamais le vrai nom rempli d'office. Avatar Rep actuel.
- Records par exercice, avec un choix par ligne : Public ou Privé. Bouton « Tout public » / « Tout privé ».
- Trois réglages : Poids des séances, Records, Séances par semaine.
- PAR DÉFAUT TOUT EST PRIVÉ, sauf le pseudo et l'avatar. Jamais partagés, même en public : poids du corps, mensurations, photos, calories, blessures, santé, âge.
- « Voir comme un ami » montre exactement ce qui sera envoyé.

## 3. Le profil d'un ami
- S'ouvre en touchant un lien, depuis une séance reçue, ou dans « Entre amis » (liste gardée sur l'iPhone, avec la date de mise à jour).
- Pseudo, avatar, dernières séances partagées, records publics. Un record privé n'apparaît pas du tout : on n'écrit pas qu'il est caché.
- Records comparés aux miens seulement chez moi (« Toi : 80 kg »), jamais renvoyés à l'ami.
- « Retirer cet ami » efface son profil de mon iPhone.
- kg ou livres selon MON réglage. Français et anglais.

## 4. Technique
- Liens existants : `k=resultat` (séance faite) et `k=profil`. Même contrôle qu'aujourd'hui : taille, exercices connus, nombres plausibles, texte nettoyé (le lien peut venir de n'importe qui).
- La donnée privée n'est PAS mise dans le lien (pas seulement cachée à l'écran). Test automatique qui décode le lien et échoue si une valeur privée s'y trouve.
- Séance à deux : les deux profils publics s'échangent à la connexion, « Cacher mes poids » reste prioritaire.
- Anciennes versions : message « mets RepFix à jour », jamais un écran vide.
- Sauvegarde et « Tout effacer » : pseudo, réglages et amis compris.

## 5. Preuves à l'écran avant d'écrire « ça marche »
Deux simulateurs, français d'un côté, anglais de l'autre, kg et livres : séance qui vient de finir ; séance d'il y a 2 semaines ; poids privés ; un record public et un privé ; pseudo changé puis repartagé ; ami retiré puis reçu de nouveau ; appli fermée au moment du lien ; séance maison sans charges ; superset ; lien abîmé.
