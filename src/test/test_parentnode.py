import unittest

from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_grandchildren2(self):
        props_grandchild = {"color": "red", "width": "50%"}
        props_parent = {"color": "blue", "center": "true"}
        grandchild_node = LeafNode("b", "grandchild", props_grandchild)
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node], props_parent)
        self.assertEqual(
            parent_node.to_html(),
            "<div color=\"blue\" center=\"true\">"
                "<span>"
                    "<b color=\"red\" width=\"50%\">grandchild</b>"
                "</span>"
            "</div>",
        )

    def test_repr(self):
        props_parent = {"color": "blue"}
        child_node = LeafNode("p", "This is lorem.")
        child_node2 = LeafNode("p", "This is Ipsum.")
        parent_node = ParentNode("h1", [child_node,child_node2], props_parent)
        self.assertEqual(
            repr(parent_node),
            "ParentNode(" \
                "Tag: h1, " \
                "Children: [" \
                    "LeafNode(Tag: p, Value: This is lorem., Props: None), " \
                    "LeafNode(Tag: p, Value: This is Ipsum., Props: None)" \
                "], " \
                "Props: {'color': 'blue'}" \
            ")"
        )

if __name__ == "__main__":
    unittest.main()