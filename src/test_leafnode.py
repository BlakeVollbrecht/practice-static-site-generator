import unittest

from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "Greetings")
        self.assertEqual(node.to_html(), "<h1>Greetings</h1>")
    
    def test_leaf_to_html_a(self):
        node = LeafNode("a", "link", {"href": "test.com"})
        self.assertEqual(node.to_html(), "<a href=\"test.com\">link</a>")


if __name__ == "__main__":
    unittest.main()
