import unittest

from main import extract_title

class TestMain(unittest.TestCase):
    def test_extract_title(self):
        md = """
docstart
# Heading

some text

"""

        title = extract_title(md)
        self.assertEqual(title, "Heading")

    def test_extract_title_complex(self):
        md = """
*docstart
# Heading #1

## Heading 2.

some text

"""

        title = extract_title(md)
        self.assertEqual(title, "Heading #1")

