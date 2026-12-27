# Electricity generation in France, 2011–2023

Vladislav Senechal and I built this dashboard at ESIEE Paris in 2024 to compare six sources of electricity across 12 regions and 94 departments.

In our Enedis extract, solar generation rose from **1.38 TWh in 2011 to 18.10 TWh in 2023**. The figures cover a changing subset of the Enedis distribution network. They don’t measure France’s total electricity production.

![Solar generation by department in 2023](docs/department-map.png)

## Reading the map

Select **Départements**, then **Éolien** and **2023**. Paris appears in white because its three records add up to zero wind generation. Corse-du-Sud appears in grey because the extract has no records for it that year.

The colour scale stays fixed when you switch years or energy sources. Hover over a department for its output in MWh. The legend uses GWh.

## Comparing regions

In 2023, Grand Est, Hauts-de-France and Occitanie accounted for **45.9%** of the 75.97 TWh in the extract. We grouped regions by code because the name of Provence-Alpes-Côte d’Azur appears with two different spellings in the CSV.

![Regional shares of electricity generation in the 2023 extract](docs/regions.png)

## Run the dashboard

The app uses Dash, pandas, Plotly and Folium. The [cleaned CSV](data/cleaned/cleaned_data.csv), map boundaries and Leaflet files are included. From a Python 3.12 virtual environment, run these commands at the project root.

```bash
python -m pip install -r requirements.txt
python main.py
```

Open [the dashboard](http://127.0.0.1:8051/). The interface is in French and works offline after installation. Run the tests with `python -m unittest discover -s tests -v`.

<details>
<summary>Data cleaning and optional rebuild</summary>

Each observation represents a municipality, year and voltage category. It can cover several generating sites. The [cleaning script](src/utils/clean_data.py) keeps records with a centroid and all six site counts, then excludes rows where `Type EPCI` contains `ZZ`. That leaves 265,746 of the 527,329 original records.

The **Distribution** tab counts observations across all 13 years. Its two histograms exclude values at or above 2,000 MWh and 500 MWh respectively.

The [Enedis catalogue entry](https://www.data.gouv.fr/fr/datasets/production-electrique-annuelle-par-filiere-a-la-maille-commune/) has changed since 2024. To reproduce this particular extract, use the [archived export on ESIEE GitLab](https://git.esiee.fr/senechav/myproject/-/tree/main/data/raw). The download script checks the file’s SHA-256 checksum.

```bash
python src/utils/get_data.py
python src/utils/clean_data.py
```

The download is about 362 MiB. Compare `data/raw/rebuilt_data.csv` with `data/cleaned/cleaned_data.csv`. The app continues to use the latter. Floating-point values can vary slightly across pandas versions.

</details>

## Credits

**Vladislav Senechal and Baptiste Ribeyrol** · [Original joint project](https://git.esiee.fr/senechav/myproject) · [French course report](https://github.com/BR-12-09/france-electricity-dashboard/blob/32333bb5f40e3795c49ff4d7a274f0ca1ab7cf89/README.md)

The report describes how we used ChatGPT for coding and debugging. AI assistance also helped with the later compatibility fixes, tests and documentation.

Data from Enedis. Department boundaries from the original project. [Leaflet 1.9.4](https://leafletjs.com/) is bundled under its [BSD 2-Clause licence](assets/vendor/leaflet/LICENSE).
