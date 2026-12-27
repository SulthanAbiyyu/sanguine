#!/bin/sh
# Runs examples/iris against the current commit, the way a program outside of the workspace would. The tests
# inside the workspace cannot tell whether the packages allow that.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
copy=$(mktemp -d)
trap 'rm -rf "$copy"' EXIT
sed "s|https://github.com/SulthanAbiyyu/sanguine\", branch: \"main\"|file://$root\", rev: \"$(git -C "$root" rev-parse HEAD)\"|" "$root/examples/iris/package.blood" > "$copy/package.blood"
cp "$root/examples/iris/main.blood" "$copy"
cd "$copy"
blood pkg lock
out=$(blood run)
echo "$out"
# The same as scikit-learn gives for these rows, trees and seeds.
[ "$out" = "accuracy: 0.9736842105263158" ]
