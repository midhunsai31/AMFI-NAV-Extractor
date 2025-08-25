#!/bin/bash
set -euo pipefail

URL="https://www.amfiindia.com/spages/NAVAll.txt"
OUT="NAVAll.txt"
TSV="nav_data.tsv"

# Download quietly
curl -s "$URL" -o "$OUT"

# Extract "Scheme Name" (field 4) and "Net Asset Value" (field 5) separated by TAB
# Skip header (NR>1)
awk -F ';' 'NR>1 {print $4 "\t" $5}' "$OUT" > "$TSV"

echo "Scheme Name and Net Asset Value extracted -> saved to $TSV"