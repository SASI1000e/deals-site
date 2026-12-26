#!/bin/sh
# Builds the 3D walk player into site/walk/ (needs Node). Run it after changing anything in walk_src/src.
set -e
cd "$(dirname "$0")"
npm install --no-audit --no-fund
rm -rf ../site/walk && mkdir -p ../site/walk
npx esbuild src/app.jsx --bundle --splitting --format=esm --minify --target=es2022 --outdir=../site/walk --entry-names=app '--chunk-names=c-[hash]' \
  --loader:.js=jsx --jsx=automatic '--define:process.env.NODE_ENV="production"' --legal-comments=eof
cp src/style.css ../site/walk/walk.css
