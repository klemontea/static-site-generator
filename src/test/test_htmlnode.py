import unittest

from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_eq_tag(self):
        node = HTMLNode("a")
        self.assertEqual(node.tag, "a")

    def test_noteq_value(self):
        node = HTMLNode("b", "1234")
        self.assertNotEqual(node.value, "345")

    def test_eq_None(self):
        node = HTMLNode()
        self.assertEqual(node.tag, None)
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)

    def test_props_to_html(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
            }
        node = HTMLNode(props=props)
        result = node.props_to_html()
        self.assertEqual(result, " href=\"https://www.google.com\" target=\"_blank\"")

    def test_eq_repr(self):
        node = HTMLNode("p1", "test", [HTMLNode()], {"color": "red"})
        self.assertEqual(repr(node), "HTMLNode(p1,test,[HTMLNode(None,None,None,None)],{'color': 'red'})")


if __name__ == "__main__":
    unittest.main()