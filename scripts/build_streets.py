#!/usr/bin/env python3
"""Generate same-origin street datasets for Zone One from a Geofabrik OSM extract."""
import json, pathlib, re, sys
import osmium

root = pathlib.Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text()
raw = re.search(r"const areas=(\[.*?\]);", html).group(1)
areas = [(name, *map(float, bounds.split(","))) for name,bounds in re.findall(r"\['([^']+)',([^\]]+)\]",raw)]
assert len(areas) == 14, areas
buckets = [[] for _ in areas]
excluded = {"motorway_link","construction","proposed","raceway","platform"}

class Handler(osmium.SimpleHandler):
    def way(self, w):
        name = w.tags.get("name")
        highway = w.tags.get("highway")
        if not name or not highway or highway in excluded:
            return
        try:
            points = [(n.ref, n.location.lon, n.location.lat) for n in w.nodes]
        except osmium.InvalidLocationError:
            return
        if len(points) < 2:
            return
        west = min(p[1] for p in points)
        east = max(p[1] for p in points)
        south = min(p[2] for p in points)
        north = max(p[2] for p in points)
        targets = [i for i,(_,s,wst,n,e) in enumerate(areas)
                   if east >= wst and west <= e and north >= s and south <= n
                   and any(s <= p[2] <= n and wst <= p[1] <= e for p in points)]
        if not targets:
            return
        item = {"type":"way","id":w.id,"tags":{"name":name,"highway":highway},
                "nodes":[p[0] for p in points],
                "geometry":[{"lon":p[1],"lat":p[2]} for p in points]}
        for i in targets:
            buckets[i].append(item)

Handler().apply_file(sys.argv[1], locations=True, idx="flex_mem")
out = root / "data"
out.mkdir(exist_ok=True)
counts = []
for i,items in enumerate(buckets):
    names = len({item["tags"]["name"] for item in items})
    if names < 30:
        raise RuntimeError(f"Insufficient data for {areas[i][0]}: {names}")
    payload = {"version":0.6,"generator":"Zone One / Geofabrik",
               "copyright":"OpenStreetMap contributors, ODbL 1.0",
               "elements":items}
    (out / f"area-{i}.json").write_text(json.dumps(payload,ensure_ascii=False,separators=(",",":"))+"\n")
    counts.append({"id":i,"name":areas[i][0],"streets":names,"ways":len(items)})
    print(areas[i][0], names, len(items))
(out / "index.json").write_text(json.dumps({"source":"https://download.geofabrik.de/europe/united-kingdom/england/greater-london.html","license":"https://www.openstreetmap.org/copyright","areas":counts},indent=2)+"\n")
