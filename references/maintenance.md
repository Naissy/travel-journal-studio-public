# Public example maintenance

Use a new workspace; preserve user edits. The public baseline contains site/ and studio/, not the original private work/ checkout. Original private instructions for work/render_site.py do not apply.

```bash
python3 scripts/check_package.py
python3 scripts/bootstrap.py --output /absolute/new-workspace
cd /absolute/new-workspace
python3 studio/build.py
python3 -m http.server 8000 --directory site
```

Edit studio/journal-model.json and studio/journal.js / journal.css, then rebuild. Assets reside in site/assets. The example is a fixed eight-day Kansai demonstration; adapt date labels, place IDs, artwork and hotspots for a new trip. It is not a general importer. The pocket guide deliberately uses original placeholder guidance; research actual destination information before delivery. Do not claim bookings, live GPS, live routing or cloud message persistence. Deployment is separate.

For repository maintenance, rebuild the baseline archive and manifest when example sources change. Never import the original private archive or its Git history.
