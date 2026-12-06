# Zone One v0.2
Mobile-first London Knowledge Trainer.

## Deploy with GitHub Pages
1. Create an empty public repository named `zone-one` on GitHub.
2. Upload the files in this directory to the root of the main branch (not the enclosing folder).
3. Settings > Pages > Build and deployment > Deploy from a branch > main > / (root) > Save.
4. Open the published HTTPS URL on Safari. Share > Add to Home Screen.
5. Load real streets while online; the starter and downloaded areas remain available offline on this device.

Local test: `python3 -m http.server 8000` in this folder, then open http://localhost:8000.

Progress and GPX processing are local, not synced. Export backups. Starter map is schematic. Area boxes are approximate. Live OSM Overpass requests require internet and may fail or be rate limited. OSM data © OpenStreetMap contributors, ODbL. No automatic Garmin integration.