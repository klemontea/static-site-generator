import unittest

from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        props = {"href": "http://test.com", "target": "_blank"}
        node = LeafNode("a", "Click here!", props)
        self.assertEqual(node.to_html(), "<a href=\"http://test.com\" target=\"_blank\">Click here!</a>")

    def test_leaf_to_html_none_value(self):
        node = LeafNode("b", None)
        with self.assertRaises(ValueError) as cm:
            node.to_html()
        self.assertEqual(str(cm.exception), "All leaf node must have value")

    def test_leaf_to_html_empty_value(self):
        node = LeafNode("b", "")
        with self.assertRaises(ValueError) as cm:
            node.to_html()
        self.assertEqual(str(cm.exception), "All leaf node must have value")

    def test_leaf_to_html_none_tag(self):
        node = LeafNode(None, value="HAHAHA")
        self.assertEqual(node.to_html(), "HAHAHA")

    def test_leaf_to_html_empty_tag(self):
        node = LeafNode("", value="HAHAHA")
        self.assertEqual(node.to_html(), "HAHAHA")

    def test_leaf_repr(self):
        node = LeafNode("p1", "test", {"color": "red"})
        self.assertEqual(repr(node), "LeafNode(Tag: p1, Value: test, Props: {'color': 'red'})")


if __name__ == "__main__":
    unittest.main()