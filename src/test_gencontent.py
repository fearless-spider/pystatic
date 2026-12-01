import unittest

from gencontent import extract_title


class TestGenContent(unittest.TestCase):
    def test_extract_title_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_extract_title_multiline(self):
        md = """
Some intro text

## Subheading

# Actual Title

More text
"""
        self.assertEqual(extract_title(md), "Actual Title")

    def test_extract_title_missing_raises(self):
        md = "## Only an h2\n\nAnd a paragraph."
        with self.assertRaises(ValueError):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
