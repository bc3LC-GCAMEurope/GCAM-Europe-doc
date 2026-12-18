# Interactive region map

`build_region_map.py` generates the two interactive maps shown in
*Model Structure > Regional representation*, which the page includes with
`.. raw:: html` and `:file:`:

- `docs/source/_static/world_regions.html`: world map of the 66 GCAM-Europe
  regions. Clicking a European region opens its data in the map of Europe.
- `docs/source/_static/region_map.html`: map of the European regions with
  their input data.

Clicking a region shows the input data that GCAM-Europe uses for it in the base
year (population, GDP, electricity production by technology, electricity trade)
and the source of its energy balance (Eurostat or IEA) in each historical year.
The years are derived from `nrg_bal_c.csv.gz` with the same rule as
`zgcameurope_L101.en_bal_Eurostat.R`.

## When to run it

Run it again after each GCAM-Europe release, or whenever the region mappings,
the Eurostat energy balance or the socioeconomic inputs change.

## Requirements

- Python 3.9 or later, with `numpy` and `shapely`
- R (`Rscript`), to read the IEA electricity data from `PREBUILT_DATA.rda`
- the XML files of the data system (`input/gcamdata/xml/socioeconomics_SSP2.xml`),
  so run `driver_drake()` first
- internet access to download the Natural Earth country shapes, or a local copy
  passed with `--geojson`

## Usage

From the `docs/` folder:

```bash
pip install numpy shapely
python tools/region_map/build_region_map.py --gcam <path to gcam_europe>
```

Options:

- `--geojson <file>`: use a local Natural Earth file (`ne_50m_admin_0_countries.geojson`)
- `--rscript <path>`: path to `Rscript` if it is not on the PATH
- `--preview <file>`: also write a standalone HTML page to check the map

## Files

- `build_region_map.py`: reads the GCAM-Europe inputs and writes the map
- `extract_iea_electricity.R`: extracts the IEA electricity output from `PREBUILT_DATA.rda`
- `template.html`: HTML, CSS and JavaScript of the map of Europe
- `world_template.html`: HTML, CSS and JavaScript of the world map
