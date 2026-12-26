# Electricity generation in France, 2011–2023

How did solar generation change between 2011 and 2023? Which regions contributed the most electricity in 2023? This French-language dashboard explores six energy sources using **265,746 observations** from a historical Enedis dataset.

Built by **Vladislav Senechal and Baptiste Ribeyrol** at ESIEE Paris in 2024 with Python, pandas, Dash, Plotly and Folium.

![Map showing photovoltaic generation by department in 2023. Grey indicates missing records.](docs/department-map.png)

## What the data show

In the filtered extract, annual solar generation rose from **1.38 TWh in 2011** to **18.10 TWh in 2023**. Across all six sources, Grand Est, Hauts-de-France and Occitanie together accounted for **45.9%** of the 2023 total.

These figures cover the retained records on the Enedis distribution network. Coverage varies by year, so the results cannot be interpreted as national generation totals.

![Breakdown of the 75.97 TWh recorded in 2023 across 12 regions. Grand Est leads with 17.5%.](docs/regions.png)

## Run locally

Download the repository or clone it with GitHub Desktop. The cleaned CSV, department boundaries and Leaflet assets are included. Once the dependencies are installed, the dashboard works offline.

With **Python 3.12** in a virtual environment, run these commands from the repository root.

```bash
python -m pip install -r requirements.txt
python main.py
```

Open [the dashboard](http://127.0.0.1:8051/). In **Filières**, pick a source to see its annual output. In **Régions**, move the year slider. In **Départements**, change the year and source, then hover over a department. **Distribution** compares two ranges of annual output.

## How to read the charts

- Each row represents one municipality, year and voltage category. A row can cover several generating sites. The histograms count these observations across all 13 years. Their upper bounds of 2,000 and 500 MWh are exclusive.
- The cleaning script keeps rows with all six site counts and a centroid. It also excludes records whose intermunicipal classification contains `ZZ`. This leaves 265,746 of the 527,329 original records.
- pandas groups records by geographic code so spelling changes do not split a region. The map uses the same scale for every selection. White indicates zero and grey indicates no record.
- The source data use MWh. The map legend uses GWh (1,000 MWh) and the annual and regional charts use TWh (1,000,000 MWh).

## Reproduce the analysis

Run the checks against the included dataset with `python -m unittest discover -s tests -v`. They cover the observation key, annual totals, regional shares, map coverage, histogram counts and Dash endpoints.

<details>
<summary>Optional rebuild from the original 2024 export</summary>

The [Enedis catalogue](https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/) has changed since the project. The download script uses the historical export from the [original ESIEE GitLab project](https://git.esiee.fr/senechav/myproject) and verifies its SHA-256 checksum. The download is approximately 362 MiB and requires access to the archive.

```bash
python src/utils/get_data.py
python src/utils/clean_data.py
```

The scripts write to `data/raw/`. Compare `rebuilt_data.csv` there with `data/cleaned/cleaned_data.csv`. The app continues to use the published snapshot. Floating-point values can differ slightly across pandas versions.

</details>

## Credits

The [original GitLab repository](https://git.esiee.fr/senechav/myproject) contains the joint coursework and its history. This GitHub copy includes a later compatibility and presentation update. The [original French report](https://github.com/BR-12-09/france-electricity-dashboard/blob/32333bb5f40e3795c49ff4d7a274f0ca1ab7cf89/README.md) documents the academic work and the use of ChatGPT for coding and debugging. AI assistance also supported the compatibility update, tests and documentation.

Data by [Enedis](https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/). Department boundaries come from the original coursework. The bundled [Leaflet 1.9.4](https://leafletjs.com/) files retain their [BSD 2-Clause license](assets/vendor/leaflet/LICENSE).
