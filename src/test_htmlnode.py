import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props(self):
        node = HTMLNode("a", "click here", None, {"href": "test.com"})
        self.assertEqual(node.props_to_html(), " href=\"test.com\"")

    def test_props_2(self):
        node = HTMLNode("a", "click here", None, {"href": "test.com", "title": "test title"})
        self.assertEqual(node.props_to_html(), " href=\"test.com\" title=\"test title\"")

    def test_props_3(self):
        node = HTMLNode("a", "click here", None, {"href": "test.com", "title": "test title", "tooltip": "test"})
        self.assertEqual(node.props_to_html(), " href=\"test.com\" title=\"test title\" tooltip=\"test\"")
    


if __name__ == "__main__":
    unittest.main()
