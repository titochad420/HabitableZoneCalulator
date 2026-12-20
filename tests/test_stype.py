import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "BetterApp"))
import Func_SType as stype


class STypeFluxTests(unittest.TestCase):
    def setUp(self):
        stype.Config.Lm1 = 1.0
        stype.Config.Lm2 = 0.5
        stype.Config.seperation = 4.0

    def test_boundaries_include_both_stars_at_each_angle(self):
        limits = (1.50, 1.10, 1.00, 0.53)
        for angle in (0, 60, 90, 180):
            with self.subTest(angle=angle):
                stype.Func_STypeHabSeperate(angle)
                for host, companion, distances in (
                    (1.0, 0.5, (stype.Config.STypea_InnerBandLib,
                                stype.Config.STypea_InnerBandTory,
                                stype.Config.STypea_Earthesque,
                                stype.Config.STypea_OuterPoint)),
                    (0.5, 1.0, (stype.Config.STypeb_InnerBandLib,
                                stype.Config.STypeb_InnerBandTory,
                                stype.Config.STypeb_Earthesque,
                                stype.Config.STypeb_OuterPoint)),
                ):
                    for distance, target in zip(distances, limits):
                        companion_distance_squared = (
                            distance ** 2 + 4.0 ** 2
                            - 2 * distance * 4.0 * math.cos(math.radians(angle))
                        )
                        flux = host / distance ** 2 + companion / companion_distance_squared
                        self.assertAlmostEqual(flux, target, places=7)

    def test_nearest_boundary_is_selected_when_there_are_multiple(self):
        stype.Config.Lm2 = 1.0
        stype.Func_STypeHabSeperate(0)
        self.assertAlmostEqual(stype.Config.STypea_Earthesque, 1.0635736151)
        self.assertLess(stype.Config.STypea_OuterPoint, 2.0)

    def test_dark_companion_reduces_to_single_star_distance(self):
        self.assertAlmostEqual(stype._distance_for_flux(1, 0, 4, 0, 0.53),
                               math.sqrt(1 / 0.53))

    def test_boundary_at_flux_minimum_and_when_it_disappears(self):
        separation = math.sqrt(8)
        distance = stype._distance_for_flux(1, 1, separation, 0, 1)
        self.assertAlmostEqual(distance, separation / 2)
        distance = stype._distance_for_flux(1, 1, separation - 1e-8, 0, 1)
        self.assertGreater(distance, separation)

    def test_invalid_inputs_do_not_partially_update_boundaries(self):
        stype.Func_STypeHabSeperate(90)
        previous = stype.Config.STypea_Earthesque
        stype.Config.seperation = 0
        with self.assertRaises(ValueError):
            stype.Func_STypeHabSeperate(90)
        self.assertEqual(stype.Config.STypea_Earthesque, previous)


if __name__ == "__main__":
    unittest.main()
