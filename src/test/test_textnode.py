import unittest

from textnode import *

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_noteq(self):
        node = TextNode("WASD Activated", TextType.CODE_TEXT, "https://youtube.com")
        node2 = TextNode("WASD Activated", TextType.CODE_TEXT, "https://youtube.ru")
        self.assertNotEqual(node, node2)

    def test_eq_content(self):
        node = TextNode("WASD Activated", TextType.CODE_TEXT)
        self.assertEqual(node.text, "WASD Activated")

    def test_noteq_content(self):
        node = TextNode("WASD Activated", TextType.CODE_TEXT)
        self.assertNotEqual(node.text_type, TextType.BOLD_TEXT)
    
    def test_eq_url(self):
        node = TextNode("WASD Activated", TextType.CODE_TEXT, "https://youtube.com")
        self.assertEqual(node.url, "https://youtube.com")
    
    def test_eq_url2(self):
        node = TextNode("WASD Activated", TextType.CODE_TEXT)
        self.assertEqual(node.url, None)

if __name__ == "__main__":
    unittest.main()