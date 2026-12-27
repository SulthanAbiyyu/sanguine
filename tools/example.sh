#!/bin/sh
# Installs the current commit the way install.sh does for users, and runs the example. The tests inside the
# workspace cannot tell whether programs outside of it can use the library.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
folder=$(mktemp -d)
trap 'rm -rf "$folder"' EXIT
cd "$folder"
SANGUINE_REPO="file://$root" SANGUINE_FILES="file://$root" SANGUINE_REF="--rev=$(git -C "$root" rev-parse HEAD)" sh "$root/install.sh" flowers
cd flowers
out=$(blood run)
echo "$out"
# The same as scikit-learn gives for these rows, trees and seeds.
[ "$out" = "accuracy: 0.9736842105263158" ]
