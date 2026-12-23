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

    def test_category_command(self):
        self.assertEqual(main(["categories"]), 0)

    def test_nine_eleven_custom_command_is_called(self):
        with patch("randomfacts.cli.nine_eleven", return_value=0) as command:
            self.assertEqual(main(["9/11"]), 0)
            command.assert_called_once_with()

    def test_911_alias_custom_command_is_called(self):
        with patch("randomfacts.cli.nine_eleven", return_value=0) as command:
            self.assertEqual(main(["911"]), 0)
            command.assert_called_once_with()

    def test_unknown_category(self):
        self.assertEqual(main(["not-a-category"]), 2)


if __name__ == "__main__":
    unittest.main()
