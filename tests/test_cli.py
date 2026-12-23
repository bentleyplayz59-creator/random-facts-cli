import unittest
from unittest.mock import patch

from randomfacts import FACTS
from randomfacts.cli import main, normalize_category


class RandomFactsTests(unittest.TestCase):
    def test_categories_exist(self):
        self.assertIn("animal", FACTS)
        self.assertIn("fast-food", FACTS)

    def test_category_normalization(self):
        self.assertEqual(normalize_category("Fast Food"), "fast-food")
        self.assertEqual(normalize_category("fast_food"), "fast-food")

    def test_categories_command(self):
        with patch("builtins.print") as output:
            self.assertEqual(main(["categories"]), 0)
            self.assertTrue(output.called)

    def test_custom_command_routes_both_aliases(self):
        with patch("randomfacts.cli.nine_eleven", return_value=0) as handler:
            self.assertEqual(main(["9/11"]), 0)
            self.assertEqual(main(["911"]), 0)
            self.assertEqual(handler.call_count, 2)

    def test_unknown_category(self):
        with patch("sys.stderr"):
            self.assertEqual(main(["not-a-category"]), 2)

    def test_invalid_count(self):
        with patch("argparse.ArgumentParser.error", side_effect=ValueError):
            with self.assertRaises(ValueError):
                main(["--count", "0", "animal"])

    def test_valid_fact_command(self):
        with patch("builtins.print") as output:
            self.assertEqual(main(["animal"]), 0)
            output.assert_called_once()


if __name__ == "__main__":
    unittest.main()
