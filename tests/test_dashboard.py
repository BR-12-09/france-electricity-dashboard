"""Contrôles de l'extrait ESIEE et des agrégations utilisées dans le dashboard."""

import unittest

import pandas as pd

from main import app
from src.data import CSV, FIELDS, SOURCES, YEARS, annual, departments, regions, totals
from src.pages import graphe1, graphe2, histogramme, maps


class DashboardTests(unittest.TestCase):
    def test_dash_endpoints(self):
        client = app.server.test_client()
        for path in ("/", "/_dash-layout", "/_dash-dependencies"):
            self.assertEqual(client.get(path).status_code, 200)
        self.assertEqual(len(client.get("/_dash-dependencies").get_json()), 3)

    def test_observation_key(self):
        keys = ["Année", "Code commune", "Domaine de tension"]
        data = pd.read_csv(CSV, usecols=keys)
        self.assertEqual(len(data), 265746)
        self.assertFalse(data.duplicated().any())
        self.assertEqual(YEARS, list(range(2011, 2024)))

    def test_source_curves(self):
        raw = pd.read_csv(CSV, usecols=["Année", *FIELDS])
        for column, source in FIELDS.items():
            curve, _ = graphe1.update_graph(source)
            self.assertEqual(list(curve.data[0].x), YEARS)
            for year, value in zip(YEARS, curve.data[0].y, strict=True):
                expected = raw.loc[raw["Année"] == year, column].sum()
                self.assertAlmostEqual(value * 1_000_000, expected, places=5)

    def test_totals_by_region(self):
        for year in YEARS:
            pie, _, legend = graphe2.update_graph(year)
            self.assertEqual(len(legend), 12)
            self.assertEqual(len(set(pie.data[0].labels)), 12)
            self.assertAlmostEqual(sum(pie.data[0].values) * 1_000_000, annual.loc[year].sum(), places=5)
        self.assertAlmostEqual(regions.loc[(2023, 44)], 13_310_792.197, places=5)

    def test_map_coverage(self):
        for year in YEARS:
            for source in SOURCES:
                features = maps.map_data(year, source)["features"]
                codes = {f["properties"]["code"] for f in features
                         if f["properties"]["color"] != maps.MISSING}
                self.assertEqual(codes, set(departments.loc[year].index))
                self.assertAlmostEqual(departments.loc[year, source].sum(),
                                       annual.loc[year, source], places=5)

    def test_missing_and_zero_are_distinct(self):
        features = maps.map_data(2023, "Éolien")["features"]
        colors = {f["properties"]["code"]: f["properties"]["color"] for f in features}
        self.assertEqual(colors["2A"], maps.MISSING)
        self.assertIn(maps.ZERO, colors.values())
        self.assertNotEqual(maps.MISSING, maps.ZERO)
        document = maps.update_map(2023, "Photovoltaïque")
        self.assertIn("L.map(", document)
        self.assertIn("/assets/vendor/leaflet/leaflet.js", document)
        ain = next(f for f in maps.map_data(2023, "Photovoltaïque")["features"]
                   if f["properties"]["code"] == "01")
        self.assertEqual(ain["properties"]["production"], "167 548,47 MWh")

    def test_histogram_counts(self):
        for limit, step in [(2000, 20), (500, 5)]:
            graph = histogramme.histogram(limit, step)
            self.assertEqual(sum(graph.data[0].y), int((totals < limit).sum()))
            self.assertEqual(graph.data[0].y[0], int((totals < step).sum()))


if __name__ == "__main__":
    unittest.main()
