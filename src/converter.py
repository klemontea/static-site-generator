from textnode import TextNode, TextType
from leafnode import LeafNode

import re

def text_node_to_html_node(text_node: TextNode):
    type = text_node.text_type
    text = text_node.text
    url = text_node.url

    if type == TextType.PLAIN_TEXT:
        return LeafNode("", text)
    if type == TextType.BOLD_TEXT:
        return LeafNode("b", text)
    if type == TextType.ITALIC_TEXT:
        return LeafNode("i", text)
    if type == TextType.CODE_TEXT:
        return LeafNode("code", text)
    if type == TextType.LINKS:
        return LeafNode("a", text, {"href": url})
    if type == TextType.IMAGES:
        return LeafNode("img", "", {"src": url, "alt": text})
    raise Exception("Invalid Text Type.")
    
def split_nodes_delimiter(old_nodes: list["TextNode"], delimiter: str, text_type: TextType) -> list["TextNode"]:
    result = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            result.append(node)
            continue
            
        new_nodes = []
        splits = node.text.split(delimiter)
        if len(splits) % 2 == 0:
            raise Exception("Incomplete delimiter.")

        for i in range(len(splits)):
            if splits[i] == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(splits[i], TextType.PLAIN_TEXT))
            else:
                new_nodes.append(TextNode(splits[i], text_type))

        result.extend(new_nodes)
    return result

def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes: list["TextNode"]) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN_TEXT:
            result.append(old_node)
            continue

        text = old_node.text
        matches = extract_markdown_images(text)

        for match in matches:
            img_name = match[0]
            img_url = match[1]
            splits = text.split(f"![{img_name}]({img_url})")

            if len(splits) == 1:
                continue
            
            first_text = splits[0]

            if first_text != "":
                result.append(TextNode(first_text, TextType.PLAIN_TEXT))
            result.append(TextNode(img_name, TextType.IMAGES, img_url))
            text = splits[1]

        if text != "":
            result.append(TextNode(text, TextType.PLAIN_TEXT))

    return result

def split_nodes_link(old_nodes: list["TextNode"]) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN_TEXT:
            result.append(old_node)
            continue
        
        text = old_node.text
        matches = extract_markdown_links(text)

        for match in matches:
            link_name = match[0]
            link_url = match[1]
            splits = text.split(f"[{link_name}]({link_url})")

            if len(splits) == 1:
                continue
            
            first_text = splits[0]

            if first_text != "":
                result.append(TextNode(first_text, TextType.PLAIN_TEXT))
            result.append(TextNode(link_name, TextType.LINKS, link_url))
            text = splits[1]

        if text != "":
            result.append(TextNode(text, TextType.PLAIN_TEXT))

    return result

def text_to_textnodes(text: str) -> list[TextNode]:
    raw = [TextNode(text, TextType.PLAIN_TEXT)]
    nodes = split_nodes_delimiter(raw, "**", TextType.BOLD_TEXT)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC_TEXT)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE_TEXT)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
