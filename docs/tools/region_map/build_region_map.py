"""Build the interactive GCAM-Europe region map for the documentation.

The map shows the GCAM regions, coloured by electricity grid region. Clicking a
region opens a panel with the input data that GCAM-Europe uses for it in the
base year, and with the source of its energy balance (Eurostat or IEA) for each
historical year.

All data are read from a GCAM-Europe checkout:

* region mappings: ``common/iso_GCAM_regID.csv``, ``common/GCAM32_to_EU.csv``, ``common/GCAM_region_names.csv``,
  ``gcam-europe/mappings/grid_regions.csv`` and ``gcam-europe/mappings/geo_to_iso_map.csv``;
* electricity and energy-balance coverage: ``gcam-europe/nrg_bal_c.csv.gz`` (Eurostat);
* IEA electricity where Eurostat has no data: ``data/PREBUILT_DATA.rda``, read by
  ``extract_iea_electricity.R`` (needs R);
* offshore wind: ``gcam-europe/eurostat_offshore_caloutputs_EUR.csv``;
* population and GDP: ``xml/socioeconomics_SSP2.xml`` (run the data system first).

Country shapes come from Natural Earth (public domain).

Usage (from docs/)::

    python tools/region_map/build_region_map.py --gcam ../../gcam_europe

Requirements: Python 3.9+, numpy, shapely; R for the IEA step.
"""

import argparse
import csv
import gzip
import io
import json
import math
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
from shapely.geometry import box, shape
from shapely.ops import transform, unary_union

HERE = Path(__file__).resolve().parent
NE_URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/"
          "geojson/ne_50m_admin_0_countries.geojson")

FIRST_HIST_YEAR = 1971     # first historical year of the energy balances
FIRST_EUROSTAT_YEAR = 1990  # Eurostat data start; earlier years come from the IEA for all regions
BASE_YEAR = 2021           # final calibration year (MODEL_FINAL_BASE_YEAR)
FIRST_EUROPEAN_ID = 28     # GCAM_region_ID of the first European region

# Eurostat SIEC products and GCAM fuels, grouped for the electricity mix
EUROSTAT_GROUPS = {
    "nuclear": ["N900H"], "coal": ["C0000X0350-0370", "C0350-0370", "P1000", "S2000"],
    "gas": ["G3000"], "oil": ["O4000XBIO"], "hydro": ["RA100"], "wind": ["RA300"],
    "solar": ["RA410", "RA420"], "bio": ["BIOE", "W6100_6220"],
}
IEA_GROUPS = {
    "biomass": "bio", "gasified biomass": "bio", "coal": "coal", "gas": "gas",
    "refined liquids": "oil", "elec_hydro": "hydro", "elec_nuclear": "nuclear",
    "elec_solar PV": "solar", "elec_wind": "wind",
}
TJ_PER_TWH = 3600.0
EJ_TO_TWH = 1e6 / 3600.0

# Map view: Lambert azimuthal equal-area projection centred on Europe
CENTER_LON, CENTER_LAT = 10, 52
VIEW = (-24.5, 33.5, 42, 71.5)   # lon/lat window shown on the map
CLIP = (-40, 25, 65, 76)         # lon/lat window kept from the shapes
WIDTH, HEIGHT = 900, 760
SKIP_ISO = {"grl"}  # Greenland belongs to the Denmark region but would dominate the view


def read_csv(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def project(lon, lat, z=None):
    lam = np.radians(lon) - math.radians(CENTER_LON)
    phi = np.radians(lat)
    p0 = math.radians(CENTER_LAT)
    k = np.sqrt(2 / (1 + math.sin(p0) * np.sin(phi) + math.cos(p0) * np.cos(phi) * np.cos(lam)))
    return k * np.cos(phi) * np.sin(lam), -k * (math.cos(p0) * np.sin(phi) - math.sin(p0) * np.cos(phi) * np.cos(lam))


def build_shapes(geojson, iso_to_id, names):
    geoms, countries = {}, {}
    for feat in geojson["features"]:
        p = feat["properties"]
        a3 = p.get("ISO_A3")
        if a3 in (None, "-99"):
            a3 = p.get("ADM0_A3")
        a3 = a3.lower()
        if a3 == "kos":
            a3 = "xkx"
        rid = iso_to_id.get(a3)
        if rid is None:
            continue
        countries.setdefault(rid, set()).add(p["NAME"])
        if a3 not in SKIP_ISO:
            geoms.setdefault(rid, []).append(shape(feat["geometry"]).buffer(0))

    x0, y0, x1, y1 = transform(project, box(*VIEW).segmentize(0.5)).bounds
    scale = min(WIDTH / (x1 - x0), HEIGHT / (y1 - y0))

    def to_path(g):
        g = g.simplify(0.0012)
        polys = [g] if g.geom_type == "Polygon" else list(getattr(g, "geoms", []))
        parts = []
        for poly in polys:
            if poly.geom_type != "Polygon" or poly.area < 2e-6:
                continue
            for ring in [poly.exterior, *poly.interiors]:
                pts = [f"{(x - x0) * scale:.1f} {(y - y0) * scale:.1f}" for x, y in ring.coords]
                parts.append("M" + "L".join(pts) + "Z")
        return "".join(parts)

    regions = []
    for rid, gs in geoms.items():
        g = unary_union(gs).intersection(box(*CLIP))
        if g.is_empty:
            continue
        d = to_path(transform(project, g))
        if d:
            regions.append({"id": rid, "key": names[rid], "name": names[rid].replace("_", " "),
                            "eu": rid >= FIRST_EUROPEAN_ID, "d": d,
                            "countries": sorted(countries[rid])})
    return {"w": round((x1 - x0) * scale), "h": round((y1 - y0) * scale), "regions": regions}


def equal_earth(lon, lat, z=None):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    lam, phi = np.radians(lon), np.radians(lat)
    th = np.arcsin(math.sqrt(3) / 2 * np.sin(phi))
    t2 = th * th
    t6 = t2 ** 3
    x = 2 * math.sqrt(3) * lam * np.cos(th) / (3 * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = th * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, -y


def build_world(geojson, iso_to_id, names, core_of=None, width=1000):
    """All GCAM regions on an Equal Earth world map (Antarctica left out)."""
    geoms, countries = {}, {}
    for feat in geojson["features"]:
        p = feat["properties"]
        a3 = p.get("ISO_A3")
        if a3 in (None, "-99"):
            a3 = p.get("ADM0_A3")
        a3 = a3.lower()
        if a3 == "kos":
            a3 = "xkx"
        rid = iso_to_id.get(a3)
        if rid is None:
            continue
        countries.setdefault(rid, set()).add(p["NAME"])
        g = shape(feat["geometry"]).buffer(0)
        if rid >= FIRST_EUROPEAN_ID and a3 not in SKIP_ISO and g.geom_type == "MultiPolygon":
            # Natural Earth includes overseas territories in some European countries (for example,
            # French Guiana in France); GCAM maps those to other regions, so keep only the European parts
            overseas = [q for q in g.geoms if not (q.centroid.x > -35 and q.centroid.y > 25)]
            g = unary_union([q for q in g.geoms if q.centroid.x > -35 and q.centroid.y > 25])
            # French Guiana is large enough to leave a gap: give it to its own GCAM region
            guf = [q for q in overseas if -56 < q.centroid.x < -51 and 1 < q.centroid.y < 7]
            if a3 == "fra" and guf and "guf" in iso_to_id:
                geoms.setdefault(iso_to_id["guf"], []).extend(guf)
                countries.setdefault(iso_to_id["guf"], set()).add("French Guiana")
        geoms.setdefault(rid, []).append(g)
    world = transform(equal_earth, box(-180, -58, 180, 84).segmentize(1))
    x0, y0, x1, y1 = world.bounds
    scale = width / (x1 - x0)
    regions = []
    for rid, gs in geoms.items():
        g = transform(equal_earth, unary_union(gs).intersection(box(-180, -58, 180, 84))).simplify(0.0025)
        polys = [g] if g.geom_type == "Polygon" else list(getattr(g, "geoms", []))
        parts = []
        polys = [q for q in polys if q.geom_type == "Polygon"]
        keep = [q for q in polys if q.area >= 4e-6] or sorted(polys, key=lambda q: q.area)[-1:]  # small islands (Malta)
        for poly in keep:
            for ring in [poly.exterior, *poly.interiors]:
                parts.append("M" + "L".join(f"{(x - x0) * scale:.1f} {(y - y0) * scale:.1f}" for x, y in ring.coords) + "Z")
        if parts:
            r = {"id": rid, "key": names[rid], "name": names[rid].replace("_", " "),
                 "eu": rid >= FIRST_EUROPEAN_ID, "d": "".join(parts), "countries": sorted(countries[rid])}
            if r["eu"] and core_of:
                r["core"] = core_of.get(names[rid])
            regions.append(r)
    return {"w": round(width), "h": round((y1 - y0) * scale), "regions": regions}


def eurostat_inputs(path, geo_to_iso, iso_to_id, names):
    """Gross electricity production and trade in BASE_YEAR, and the years with data, by region."""
    years = [str(y) for y in range(FIRST_EUROSTAT_YEAR, BASE_YEAR + 1)]
    product_group = {c: g for g, cs in EUROSTAT_GROUPS.items() for c in cs}
    elec, iso_years = {}, {}
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            iso = geo_to_iso.get(r["geo"])
            if not iso:
                continue
            # A country "has" a year when any value of its energy balance is available
            have = iso_years.setdefault(iso, set())
            have.update(y for y in years if r["X" + y] not in ("NA", ""))
            rid = iso_to_id.get(iso)
            if rid is None or rid < FIRST_EUROPEAN_ID or r["X" + str(BASE_YEAR)] in ("NA", ""):
                continue
            v = float(r["X" + str(BASE_YEAR)]) / TJ_PER_TWH
            e = elec.setdefault(names[rid], {})
            if r["nrg_bal"] == "GEP":
                k = "total" if r["siec"] == "TOTAL" else product_group.get(r["siec"])
                if k:
                    e[k] = e.get(k, 0) + v
            elif r["nrg_bal"] in ("IMP", "EXP") and r["siec"] == "E7000":
                k = "imp" if r["nrg_bal"] == "IMP" else "exp"
                e[k] = e.get(k, 0) + v
    return elec, iso_years


def source_periods(region_isos, iso_years):
    """Eurostat/IEA source of the energy balance by historical year, as in zgcameurope_L101.

    A year comes from the IEA when it is before FIRST_EUROSTAT_YEAR, or when at least one
    country of the region has no Eurostat value at all in that year (``year_filters``).
    Regions with no country in Eurostat use the IEA for all years.
    """
    in_eurostat = [i for i in region_isos if i in iso_years]
    seq = []
    for y in range(FIRST_HIST_YEAR, BASE_YEAR + 1):
        eurostat = (bool(in_eurostat) and y >= FIRST_EUROSTAT_YEAR
                    and all(str(y) in iso_years[i] for i in in_eurostat))
        seq.append((y, "E" if eurostat else "I"))
    periods = []
    for y, s in seq:
        if periods and periods[-1][2] == s:
            periods[-1][1] = y
        else:
            periods.append([y, y, s])
    return periods


def iea_electricity(gcam, rscript):
    rda = gcam / "input/gcamdata/data/PREBUILT_DATA.rda"
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "iea_elec.csv"
        subprocess.run([rscript, str(HERE / "extract_iea_electricity.R"), str(rda), str(out), str(BASE_YEAR)],
                       check=True)
        return read_csv(out)


def socioeconomics(path):
    text = path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<region name="([^"]+)">(.*?)</region>', text, re.S):
        body = m.group(2)
        pop = re.search(rf'populationMiniCAM year="{BASE_YEAR}">\s*<totalPop>([\d.eE+-]+)', body)
        gdp = re.search(rf'nationalAccount year="{BASE_YEAR}">.*?<GDP>([\d.eE+-]+)', body, re.S)
        if pop and gdp:
            out[m.group(1)] = {"pop": float(pop.group(1)), "gdp": float(gdp.group(1))}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gcam", required=True, type=Path, help="root of the GCAM-Europe repository")
    ap.add_argument("--out", type=Path, default=HERE.parents[1] / "source/_static/region_map.html")
    ap.add_argument("--geojson", help="Natural Earth admin-0 countries GeoJSON (path or URL)", default=NE_URL)
    ap.add_argument("--rscript", default="Rscript", help="Rscript executable")
    ap.add_argument("--link", default="electricity.html", help="link to the electricity page, relative to the page that includes the map")
    ap.add_argument("--preview", type=Path, help="also write a standalone HTML page for checking the map")
    args = ap.parse_args()

    ext = args.gcam / "input/gcamdata/inst/extdata"
    iso_to_id = {r["iso"]: int(r["GCAM_region_ID"]) for r in read_csv(ext / "common/iso_GCAM_regID.csv")}
    names = {int(r["GCAM_region_ID"]): r["region"] for r in read_csv(ext / "common/GCAM_region_names.csv")}
    grid = {r["region"]: r["grid_region"] for r in read_csv(ext / "gcam-europe/mappings/grid_regions.csv")}
    geo_to_iso = {r["geo"]: r["iso"] for r in read_csv(ext / "gcam-europe/mappings/geo_to_iso_map.csv") if r["iso"]}

    if re.match(r"https?://", args.geojson):
        with urllib.request.urlopen(args.geojson) as resp:
            geojson = json.load(resp)
    else:
        geojson = json.loads(Path(args.geojson).read_text(encoding="utf-8"))
    shapes = build_shapes(geojson, iso_to_id, names)
    for r in shapes["regions"]:
        r["grid"] = grid.get(r["key"])

    elec, iso_years = eurostat_inputs(ext / "gcam-europe/nrg_bal_c.csv.gz", geo_to_iso, iso_to_id, names)
    iea_rows = iea_electricity(args.gcam, args.rscript)
    socio = socioeconomics(args.gcam / "input/gcamdata/xml/socioeconomics_SSP2.xml")
    offshore = {r["country_name"]: float(r[str(BASE_YEAR)])
                for r in read_csv(ext / "gcam-europe/eurostat_offshore_caloutputs_EUR.csv")}

    inputs = {}
    for rid, name in names.items():
        d = dict(socio.get(name, {}))
        if rid >= FIRST_EUROPEAN_ID:
            isos = [i for i, r in iso_to_id.items() if r == rid]
            d["src"] = source_periods(isos, iso_years)
            if d["src"][-1][2] == "E" and name in elec:
                d["el"], d["elsrc"] = elec[name], "E"
            else:  # base year from the IEA
                e = {}
                for row in iea_rows:
                    if iso_to_id.get(row["iso"]) == rid:
                        k = IEA_GROUPS.get(row["fuel"], "other")
                        e[k] = e.get(k, 0) + float(row["value_EJ"]) * EJ_TO_TWH
                if e:
                    e["total"] = sum(e.values())
                    d["el"], d["elsrc"] = e, "I"
            if d.get("el"):
                d["el"] = {k: round(v, 2) for k, v in d["el"].items()}
            if offshore.get(name, 0) > 0:
                d["off"] = round(offshore[name], 1)
        inputs[name] = d

    html = (HERE / "template.html").read_text(encoding="utf-8")
    for k, v in {"__W__": str(shapes["w"]), "__H__": str(shapes["h"]),
                 "__DATA__": json.dumps(shapes, separators=(",", ":")),
                 "__INPUTS__": json.dumps(inputs, separators=(",", ":")),
                 "__LINKS__": json.dumps(args.link),
                 "__Y0__": str(FIRST_HIST_YEAR), "__Y1__": str(BASE_YEAR)}.items():
        html = html.replace(k, v)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    print(f"Wrote {args.out} ({len(html) // 1024} KB, {len(shapes['regions'])} regions)")
    # GCAM-core (GCAM 32-region) region that each European region comes from
    core_of = {r["GCAMEU_region"]: r["GCAM32_region"] for r in read_csv(ext / "common/GCAM32_to_EU.csv")}
    world = build_world(geojson, iso_to_id, names, core_of)
    whtml = (HERE / "world_template.html").read_text(encoding="utf-8")
    for k, v in {"__W__": str(world["w"]), "__H__": str(world["h"]),
                 "__DATA__": json.dumps(world, separators=(",", ":"))}.items():
        whtml = whtml.replace(k, v)
    wout = args.out.with_name("world_regions.html")
    wout.write_text(whtml, encoding="utf-8")
    print(f"Wrote {wout} ({len(whtml) // 1024} KB, {len(world['regions'])} regions)")
    if args.preview:
        args.preview.with_name("world_preview.html").write_text(
            '<!DOCTYPE html><html><head><meta charset="utf-8"><title>GCAM world regions</title></head>'
            '<body style="font-family:Lato,Helvetica,Arial,sans-serif;margin:24px;max-width:900px">' + whtml + "</body></html>",
            encoding="utf-8")
    if args.preview:
        args.preview.write_text('<!DOCTYPE html><html><head><meta charset="utf-8">'
                                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                                '<title>GCAM-Europe region map</title></head>'
                                '<body style="font-family:Lato,Helvetica,Arial,sans-serif;margin:24px;max-width:1150px">'
                                + html + "</body></html>", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
