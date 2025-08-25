# AMFI NAV Extractor

Shell script to download AMFI's `NAVAll.txt`, extract **Scheme Name** and **Net Asset Value**, and save to TSV.  
Source: https://www.amfiindia.com/spages/NAVAll.txt

## Quickstart
```bash
# Make executable
chmod +x nav_extractor.sh

# Run
./nav_extractor.sh

# Output
# -> nav_data.tsv

# (Optional) Convert TSV to JSON using Python helper
python to_json.py nav_data.tsv nav_data.json
```

## Field Notes
- The AMFI file is a semicolon (`;`) delimited text with a header row.
- This script assumes **field 4 = Scheme Name** and **field 5 = Net Asset Value**.
- Verify fields periodically; AMFI may update schema.

## TSV vs JSON
- **TSV** is compact and ideal for spreadsheets and Pandas.
- **JSON** is better for APIs and hierarchical data exchange.
Choose based on downstream use.

## License
MIT