#!/usr/bin/env bash
# Sync chapters/ source content into website/docs/ for Docusaurus build.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DOCS="$ROOT/website/docs"

rm -rf "$DOCS"
mkdir -p "$DOCS/MATEMATICA" "$DOCS/INFORMATICA"

cp "$ROOT/chapters/landing-page/README.md" "$DOCS/README.md"

# MATEMATICA pages (ytvideos files land in MATEMATICA/ per sidebars.js)
for f in manuale materiale-58 materiale-912 programe bacalaureat subiecte plan-recapitulare-x test-ecuatii; do
  cp "$ROOT/chapters/MATEMATICA/${f}.md" "$DOCS/MATEMATICA/${f}.md"
done
for f in telescoala telescoala-liceu khan rezvexamen; do
  cp "$ROOT/chapters/MATEMATICA/ytvideos/${f}.md" "$DOCS/MATEMATICA/${f}.md"
done
for f in "$ROOT"/chapters/MATEMATICA/ytvideos/saptamana-*.md; do
  cp "$f" "$DOCS/MATEMATICA/$(basename "$f")"
done

# Bacalaureat 2030 program pages (subfolder)
if [ -d "$ROOT/chapters/MATEMATICA/programe-bac-2030" ]; then
  cp -r "$ROOT/chapters/MATEMATICA/programe-bac-2030" "$DOCS/MATEMATICA/programe-bac-2030"
fi

# Copy media assets to static/media/
rm -rf "$ROOT/website/static/media"
mkdir -p "$ROOT/website/static/media"
if [ -d "$ROOT/chapters/MATEMATICA/media" ]; then
  cp "$ROOT/chapters/MATEMATICA/media"/* "$ROOT/website/static/media/" 2>/dev/null || true
fi

# Fix image paths for docs/MATEMATICA/*.md (media served from static/)
sed -i 's|src="../media/|src="/media/|g' "$DOCS"/MATEMATICA/*.md 2>/dev/null || true
sed -i 's|src="../../media/|src="/media/|g' "$DOCS"/MATEMATICA/*.md 2>/dev/null || true

# INFORMATICA pages — copy every .md except section README (handled via generated index)
for f in "$ROOT/chapters/INFORMATICA"/*.md; do
  base="$(basename "$f")"
  [[ "$base" == "README.md" ]] && continue
  cp "$f" "$DOCS/INFORMATICA/$base"
done

# Fix leftover Jekyll liquid in synced docs
sed -i 's|{{ site.baseurl }}{% link /assets/AnatomyProgramMemoryDuarte.pdf %}|https://manybutfinite.com/post/anatomy-of-a-program-in-memory/|g' \
  "$DOCS"/INFORMATICA/pointeri.md 2>/dev/null || true

echo "Synced chapters -> website/docs/"
