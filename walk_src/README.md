# The 3D walk through Rhodes Old Town

Source of `/guides/rhodes-walk/`. `sh build.sh` bundles `src/` into `site/walk/` (commit both). The pages are made by
`rhodes_walk.py`; texts in 15 languages are in `templates/walk/`.

- `src/app.jsx` interface; `src/worldLife.js` engine, people, camera; `src/rhodesTown.js` the town (generated); `src/cityDetails.js` street details.
- Libraries: three.js, React, lucide (MIT/ISC). Models, textures and photographs: see Credits in the walk's Settings.
