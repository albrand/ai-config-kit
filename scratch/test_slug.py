import unittest
from slug import slug


class Slug(unittest.TestCase):
    def test_spaces(self):
        self.assertEqual(slug("Hello World"), "hello-world")

    def test_trims(self):
        self.assertEqual(slug("  Hello World "), "hello-world")

    def test_underscores(self):
        self.assertEqual(slug("hello_world"), "hello-world")


if __name__ == "__main__":
    unittest.main()
