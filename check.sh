#!/bin/bash
# Regenerate every CNF, compare with the shipped copy, verify every DRAT proof.
set -eu
cd "$(dirname "$0")"
DRAT_TRIM=${DRAT_TRIM:-drat-trim}
python3 verify.py
mkdir -p .check-tmp
for spec in "2 37 7" "2 37 8" "2 37 9" "2 37 10" "2 37 11" \
            "3 41 7" "3 41 8" "3 41 9" "3 41 10" "3 41 11" \
            "4 49 9" "4 49 10" "4 49 11" "8 61 11" "9 61 11"; do
  set -- $spec; f=n12k$1E$2D$3
  python3 encode.py 12 $1 $2 $3 .check-tmp/$f.cnf >/dev/null
  gzip -dc certs/$f.cnf.gz | cmp - .check-tmp/$f.cnf
  gzip -dc certs/$f.drat.gz > .check-tmp/$f.drat
  out=$("$DRAT_TRIM" .check-tmp/$f.cnf .check-tmp/$f.drat 2>&1 | grep -E "VERIFIED|ERROR" || true)
  echo "$f $out"
  case "$out" in *VERIFIED*) ;; *) echo "FAILED: $f"; exit 1;; esac
done
rm -rf .check-tmp
echo "ALL CHECKS PASSED"
