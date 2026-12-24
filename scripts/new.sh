#!/bin/sh
# Start a new project: scripts/new.sh 02-led
set -eu
cd "$(dirname "$0")/.."
name=${1:-}
case $name in
  "" | *[!a-z0-9-]*) echo "Give a name like P=02-led (small letters, numbers, dashes)"; exit 1 ;;
esac
dir=projects/$name
[ ! -e "$dir" ] || { echo "$dir already exists"; exit 1; }
mkdir -p "$dir"
cp projects/01-blink/sketch.yaml "$dir/"
cat > "$dir/$name.ino" <<EOF
// $name

void setup() {
  Serial.begin(115200);
}

void loop() {
}
EOF
cat > "$dir/README.md" <<EOF
# $name

What it does.

- **Parts:**
- **Wiring:**
- **Run:** \`make upload P=$name\`
EOF
echo "Created $dir"
