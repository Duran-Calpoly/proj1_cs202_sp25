import unittest
from proj1 import *
#proj1.py should contain your data class and function definitions
#these do not contribute positivly to your grade. 
#but your grade will be lowered if they are missing

class TestRegionFunctions(unittest.TestCase):

    def test_emissions_per_capit(self):
        self.assertAlmostEqual(emissions_per_capita(region_conditions[0]), 1.89189,delta = 0.005 )
        self.assertEqual(emissions_per_capita(region_conditions[2]), 0.0)
        

    def test_area(self):
        self.assertAlmostEqual(area(region_conditions[1].region.rect), 4309.693, delta = 0.05 )
        

    def test_emissions_per_square_km(self):
        self.assertAlmostEqual(emissions_per_square_km(region_conditions[2]), 305.11, delta = 0.05)
        

    def test_densest(self):
        self.assertEqual(densest(region_conditions), 'Tokyo')
        

    def test_project_condition(self):

        self.assertEqual(project_condition(region_conditions[3], 6).region.terrain, 'forest')
        self.assertEqual(project_condition(region_conditions[3], 6).year, 2030 )
        self.assertAlmostEqual(project_condition(region_conditions[3], 6).ghg_rate, 1000600.1500200016, delta = 0.05 )
        self.assertEqual(project_condition(region_conditions[3], 6).pop, 150090)
        
if __name__ == '__main__':
    unittest.main()


