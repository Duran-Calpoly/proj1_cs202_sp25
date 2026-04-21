import unittest
from proj1 import *
#proj1.py should contain your data class and function definitions
#these do not contribute positivly to your grade. 
#but your grade will be lowered if they are missing

class TestRegionFunctions(unittest.TestCase):

    def test_emissions_per_capita1(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "San Fransisco", "other"), 2024, 100, 250.0)
        self.assertAlmostEqual(emissions_per_capita(rc), 2.5)

    def test_emissions_per_capita2(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "Arctic", "ocean"), 2024, 0, 250.0)
        self.assertEqual(emissions_per_capita(rc), 0.0)

    def test_area1(self):
        gr = GlobeRect(0.0, 1.0, 0.0, 1.0)
        self.assertAlmostEqual(area(gr), (6378.1 ** 2) * math.radians(1.0) * abs(math.sin(math.radians(1.0)) - math.sin(math.radians(0.0))))

    def test_area2(self):
        gr = GlobeRect(-10.0, 10.0, 170.0, -170.0)
        self.assertAlmostEqual(area(gr), (6378.1 ** 2) * math.radians(20.0) * abs(math.sin(math.radians(10.0)) - math.sin(math.radians(-10.0))))

    def test_emissions_per_square_km(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "India", "other"), 2024, 100, 500.0)
        self.assertAlmostEqual(emissions_per_square_km(rc), 500.0 / area(rc.region.rect))

    def test_densest1(self):
        rc1 = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "Lisbon", "other"), 2024, 100, 10.0)
        rc2 = RegionCondition(Region(GlobeRect(0, 0.2, 0, 0.2), "Paris", "other"), 2024, 100, 10.0)
        self.assertEqual(densest([rc1, rc2]), "Paris")

    def test_densest2(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "Rome", "other"), 2024, 100, 10.0)
        self.assertEqual(densest([rc]), "Rome")

    def test_project_condition1(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "Florence", "other"), 2024, 1000, 2000.0)
        result = project_condition(rc, 2)
        self.assertEqual(result.region, rc.region)
        self.assertEqual(result.year, 2026)

    def test_project_condition2(self):
        rc = RegionCondition(Region(GlobeRect(0, 1, 0, 1), "Atlantic", "ocean"), 2024, 0, 500.0)
        result = project_condition(rc, 3)
        self.assertEqual(result.pop, 0)
        self.assertEqual(result.ghg_rate, 0.0)


if __name__ == '__main__':
    unittest.main()
