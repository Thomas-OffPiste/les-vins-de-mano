# Les Vins de Mano

Site de la famille, publié sur Netlify : https://les-vins-de-mano.netlify.app

- `site/` : le site tel qu'il est en ligne (HTML, CSS, JS, images, vidéo), en français et en anglais (`site/en/`).
- `sources/` : les scripts qui fabriquent le site (`build.py`) et les traductions (`traductions.json`).
- `netlify.toml` : réglages Netlify (dossier publié, en-têtes, redirections). Tant que le site est une maquette, il est caché aux moteurs de recherche (`noindex`).

Chaque envoi sur la branche `main` republie le site automatiquement.

- `jeu/` : le jeu de Mano, publié par un second projet Netlify (https://jeu-les-vins-de-mano.netlify.app) dont le dossier de base est `jeu`.

