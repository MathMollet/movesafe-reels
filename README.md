# MoveSafe — Reels Instagram

Gabarit des Reels motion « La règle de la semaine » (référence validée le 21 décembre 2026).

- `regle-01-depot-de-garantie/` : Reel de référence (HyperFrames).
  - `build.py` génère `index.html` à partir des minutages de la voix off (`vo_words.json`).
  - `assets/audio/vo.mp3` : voix off ElevenLabs (voix « Mathieu – Relaxed and Smooth »).
  - Rendu : `npx hyperframes render -f 30 -o reel.mp4` dans le dossier.
- Règles de production : voir la stratégie Instagram du projet Claude MoveSafe, section « Reel de référence ».

Les vidéos à publier sont déposées dans le dépôt public `movesafe-medias`, d'où Metricool les récupère.
