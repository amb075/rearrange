import unittest
from name_generator import generate_names

class TestNameGenerator(unittest.TestCase):

    def setUp(self):
        self.names = ["Alice", "Bob", "Charlie"]
        self.last_names = ["Smith", "Johnson", "Williams"]

    def test_output_count(self):
        # Verify the function returns the exact number of requested names
        result = generate_names(self.names, self.last_names, 5)
        self.assertEqual(len(result), 5)

    def test_zero_count(self):
        # Verify requesting 0 names returns an empty list
        result = generate_names(self.names, self.last_names, 0)
        self.assertEqual(result, [])

    def test_valid_name_combinations(self):
        # Verify every generated name uses valid parts from the input lists
        result = generate_names(self.names, self.last_names, 10)
        for full_name in result:
            first, last = full_name.split(" ")
            self.assertIn(first, self.names)
            self.assertIn(last, self.last_names)

    def test_empty_input_lists_raises_error(self):
        # Verify empty lists trigger an IndexError from random.choice()
        with self.assertRaises(IndexError):
            generate_names([], self.last_names, 3)

if __name__ == "__main__":
    unittest.main()
