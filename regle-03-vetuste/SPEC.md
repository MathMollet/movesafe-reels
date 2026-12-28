# Gabarit B : « le bureau vu de dessus »
Un seul décor continu, sans coupe. La caméra suit le tableau `K` de `gabarit.tpl` : [début, fin, x, y, zoom, rotation, bascule, dérive…].
Nuit sous la lampe = le risque. Balayage du soleil = la solution MoveSafe. Fin identique au gabarit A.

Pour un nouveau sujet
1. Générer la voix, écrire `vo_words.json` ([mot, début, fin]) et `assets/audio/vo.mp3` (-15 LUFS).
2. `build.py` : TOTAL, PHRASES (sous-titres et mots surlignés), contenus des objets.
3. `gabarit.tpl` : remplacer les objets A à E, puis recaler `K` et les animations sur la voix. Tout ce qui bouge passe par des transforms.
4. `python3 textures.py` seulement si une matière change ; `python3 build.py` ; captures ; rendu à 30 i/s.

À garder : textes entre y = 390 et 1110 (voiles en haut et en bas), sous-titres à y = 1150, mention « Exemple » sur tout chiffre qui n'est pas dans la loi, crayon ou objet comme transition.
Couverture : capture à 3,35 s avec `.cap{opacity:0!important}`.
