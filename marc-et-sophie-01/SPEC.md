# Gabarit « Marc et Sophie » (humour, un épisode par semaine, le jeudi)

Épisode de référence, validé par Mathieu le 29 décembre 2026. 27 s, 1080 × 1920, 30 i/s.

## Refaire un épisode
1. Copier ce dossier, garder à côté le dossier `personnage` (`perso.py` : SVG `marc`, `sophie`, `DEFS`). `son.py` lit aussi `../essai-marc-sophie/` (scène de nuit de l'épisode 1) : pour un nouvel épisode, remplacer ces chemins par les nouvelles prises.
2. Voix, ElevenLabs `eleven_v4`, une génération par personnage et par partie, jamais relancée pour réessayer :
   - Marc `NRIGq7gNXRQewTnhBErL` (Mathieu – Relaxed and Smooth), balises [deadpan], [long pause]
   - Sophie `d3AXX0BlgJHYFCuH9X88` (Emilie - Friendly podcast voice)
   - 4 prises : dialogue de Sophie, dialogue de Marc, règle dite par Sophie, fin dite par Marc.
3. `son.py` : découpe et place les répliques, puis calcule `env.json` (ouverture des bouches, 30 valeurs par seconde).
4. `build.py` : `CAPS` sous-titres, `K` caméra de nuit, `D` caméra de jour, `LID` paupières, `LK` regard, `BR` sourcils, `TI` tête, `BL` clignements. Clés `so` Sophie, `ma` Marc la nuit, `mb` Marc à la fin.
5. `check`, captures, rendu, puis TOUJOURS revoir des images du MP4 final, surtout les yeux de Marc à la fin.

## Structure
- 0 à 13 s, nuit : le dialogue. Accroche dès la première réplique. Silence avant la chute.
- 13 s : la caméra entre dans la fenêtre de Sophie, le jour se lève.
- 13,5 à 20,5 s, jour : Sophie donne la règle sur l'écran MoveSafe, rappel de la blague sur le dernier mot.
- 20,7 à 27 s : logo, clic sur « S'abonner », Marc dit la phrase de fin, silence, dernière pique liée à l'épisode.

## Pièges connus
- Un masque SVG placé dans une scène cachée ne fonctionne plus : chaque copie d'un personnage a ses propres identifiants (`MB`).
- Tout le texte reste entre 288 et 1 248 px de haut, y compris le tampon.
- La couverture : image de la chute sans sous-titre, 2 lignes en Inter Display Black.
- Accroche écrite (`#acc`) : visible dès l'image 0, 8 mots au maximum, sort vers 3 s ; les puces du haut arrivent ensuite.
- La date affichée sur la photo doit être antérieure à la date de publication.
