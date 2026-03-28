import unittest

from process import *

class TestProcess(unittest.TestCase):

    def test_block_to_block_type_heading(self):
        block_type = block_to_block_type("### Test")
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_to_block_type_heading2(self):
        block_type = block_to_block_type("###### Test")
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_to_block_type_heading_fail(self):
        block_type = block_to_block_type("######### Test")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self):
        block_type = block_to_block_type("```\nif (true):```")
        self.assertEqual(block_type, BlockType.CODE)

    def test_block_to_block_type_code_fail(self):
        block_type = block_to_block_type("```\nif (true):``")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_to_block_type_code_fail2(self):
        block_type = block_to_block_type("```if (true):```")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_to_block_type_quote(self):
        block_type = block_to_block_type("> Veni Vidi Vici")
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_to_block_type_quote2(self):
        block_type = block_to_block_type(">Veni Vidi Vici")
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_to_block_type_unordered(self):
        block_type = block_to_block_type("- Banana")
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_unordered_fail(self):
        block_type = block_to_block_type("-Banana")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_to_block_type_ordered(self):
        block_type = block_to_block_type("1. Banana\n2. Apple\n3. Tomato")
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

    def test_block_to_block_type_ordered_fail(self):
        block_type = block_to_block_type("1. Banana\n2. Apple\n4. Tomato")
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
            """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        md = """
## This _should_ be **Heading** 2
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>This <i>should</i> be <b>Heading</b> 2</h2></div>",
        )

    def test_quote(self):
        md = """
> This is **my** quote 1
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is <b>my</b> quote 1</blockquote></div>",
        )

    def test_quote2(self):
        md = """
>This is another **my** quote
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is another <b>my</b> quote</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- List 1
- List 2
- List 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>List 1</li><li>List 2</li><li>List 3</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. List 1
2. List 2
3. List 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>List 1</li><li>List 2</li><li>List 3</li></ol></div>",
        )
    
    def test_extract_title(self):
        md = """
Why ssso what the
# Pentagon
Dooobeedoo
"""
        title = extract_title(md)
        self.assertEqual(title, "Pentagon")

    def test_extract_title_fail(self):
        md = """
Why ssso what the
Pentagon
Dooobeedoo
"""
        with self.assertRaises(Exception) as cm:
            extract_title(md)
        self.assertEqual(str(cm.exception), "h1 header not found!")


if __name__ == "__main__":
    unittest.main()