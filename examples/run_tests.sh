#!/bin/sh
# Runs the tests of every example. Needs Python 3.10+.
set -e
cd "$(dirname "$0")"
for dir in hex-to-tokens token-resolver one-time-code; do
  echo "== $dir"
  (cd "$dir" && python3 -m unittest -q)
done
