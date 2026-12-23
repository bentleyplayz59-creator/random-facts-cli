#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="1.0.0"
PKG="random-facts-cli"
STAGE="$ROOT/build/$PKG"
OUT="$ROOT/dist"

rm -rf "$STAGE" "$OUT"
mkdir -p "$STAGE/DEBIAN" "$STAGE/usr/lib/$PKG/randomfacts" "$STAGE/usr/bin" "$STAGE/usr/share/doc/$PKG" "$OUT"

install -m 0644 "$ROOT/src/randomfacts/__init__.py" "$STAGE/usr/lib/$PKG/randomfacts/__init__.py"
install -m 0644 "$ROOT/src/randomfacts/cli.py" "$STAGE/usr/lib/$PKG/randomfacts/cli.py"
install -m 0644 "$ROOT/src/randomfacts/custom_commands.py" "$STAGE/usr/lib/$PKG/randomfacts/custom_commands.py"
install -m 0644 "$ROOT/debian/control" "$STAGE/DEBIAN/control"
install -m 0644 "$ROOT/debian/copyright" "$STAGE/usr/share/doc/$PKG/copyright"

cat > "$STAGE/usr/bin/fact" <<'EOF'
#!/usr/bin/python3
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/usr/lib/random-facts-cli")
from randomfacts.cli import main
raise SystemExit(main())
EOF
chmod 0755 "$STAGE/usr/bin/fact"

dpkg-deb --root-owner-group --build "$STAGE" "$OUT/${PKG}_${VERSION}_all.deb"
printf 'Built package: %s\n' "$OUT/${PKG}_${VERSION}_all.deb"
