#!/bin/bash
# Verification script for spec file format
# Checks that all 0*.md files in specs/ have required sections

cd "$(dirname "$0")"

all_pass=true
for f in specs/0*.md; do
    if ! grep -q '## Özet' "$f"; then
        echo "FAIL: $f missing '## Özet'"
        all_pass=false
    fi
    if ! grep -q '## Bağlam' "$f"; then
        echo "FAIL: $f missing '## Bağlam'"
        all_pass=false
    fi
    if ! grep -q '## Kapsam' "$f"; then
        echo "FAIL: $f missing '## Kapsam'"
        all_pass=false
    fi
done

if $all_pass; then
    echo "OK"
    exit 0
else
    exit 1
fi
