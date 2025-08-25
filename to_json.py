import csv, json, sys

if len(sys.argv) < 3:
    print("Usage: python to_json.py nav_data.tsv nav_data.json")
    sys.exit(1)

tsv_path, json_path = sys.argv[1], sys.argv[2]
rows = []
with open(tsv_path, newline='', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter='\t')
    for r in reader:
        if len(r) >= 2:
            rows.append({"scheme_name": r[0], "nav": r[1]})

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)

print(f"Wrote {len(rows)} records to {json_path}")