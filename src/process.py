import os
import pathlib

from textnode import *
from converter import *
from enums.block_type import BlockType
from parentnode import ParentNode

def markdown_to_blocks(markdown: str) -> list[str]:
    result = []
    splits = markdown.split("\n\n")
    
    for block in splits:
        clean_block = block.strip()
        if clean_block == "":
            continue
        result.append(clean_block)

    return result

def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].endswith("```"):
        return BlockType.CODE
    
    if block.startswith((">", "> ")):
        for line in lines:
            if not line.startswith((">", "> ")):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    
    if block.startswith("1. "):
        for i in range(len(lines)):
            if not lines[i].startswith(f"{i+1}. "):
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> ParentNode:
    structures = []
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        type = block_to_block_type(block)
        if type == BlockType.HEADING:
            structures.append(construct_heading(block))
        elif type == BlockType.PARAGRAPH:
            structures.append(construct_paragraph(block))
        elif type == BlockType.CODE:
            structures.append(construct_code(block))
        elif type == BlockType.QUOTE:
            structures.append(construct_quote(block))
        elif type == BlockType.UNORDERED_LIST:
            structures.append(construct_unordered_list(block))
        elif type == BlockType.ORDERED_LIST:
            structures.append(construct_ordered_list(block))

    return ParentNode("div", structures)

def construct_heading(block: str) -> ParentNode:
    count = 0
    for ch in block:
        if ch != "#":
            break
        count += 1
        
    tag = f"h{count}"
    value = block[count+1:]
    children = text_to_children(value)

    return ParentNode(tag, children)

def construct_paragraph(block: str) -> ParentNode:
    children = text_to_children(block.replace("\n", " "))
    return ParentNode("p", children)

def construct_code(block: str) -> ParentNode:
    text_node = TextNode(block[4:-3], TextType.PLAIN_TEXT)
    html_node = text_node_to_html_node(text_node)
    pre_child = ParentNode("code", [html_node])
    return ParentNode("pre", [pre_child])

def construct_quote(block: str) -> ParentNode:
    stripped_lines = []    
    lines = block.split("\n")

    for line in lines:
        stripped_lines.append(line.lstrip(">").strip())

    content = " ".join(stripped_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)

def construct_unordered_list(block: str) -> ParentNode:
    splits = block.split("\n")
    ul_child = []

    for line in splits:
        value = line[2:]
        children = text_to_children(value)
        ul_child.append(ParentNode("li", children))

    return ParentNode("ul", ul_child)

def construct_ordered_list(block: str) -> ParentNode:
    splits = block.split("\n")
    ol_child = []

    for line in splits:
        value = line[3:]
        children = text_to_children(value)
        ol_child.append(ParentNode("li", children))

    return ParentNode("ol", ol_child)
    
def text_to_children(text: str) -> list[ParentNode]:
    result = []
    text_nodes = text_to_textnodes(text)

    for text_node in text_nodes:
        result.append(text_node_to_html_node(text_node))

    return result

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("h1 header not found!")

def read_file_content(file_path: pathlib.Path) -> str:
    f = open(file_path)
    markdown_content = f.read()
    f.close()
    return markdown_content

def write_file_content(target_path: pathlib.Path, content: str):
    f = open(target_path, "w")
    f.write(content)
    f.close()

def generate_page(basepath: str, 
                  from_path: pathlib.Path, 
                  template_path: pathlib.Path, 
                  dest_path: pathlib.Path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    markdown_content = read_file_content(from_path)
    template_content = read_file_content(template_path)
    markdown_htmlnode = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)
    template_content = template_content.replace("{{ Title }}", title)
    template_content = template_content.replace("{{ Content }}", markdown_htmlnode)
    template_content = template_content.replace("href=\"/", f"href=\"{basepath}")
    template_content = template_content.replace("src=\"/", f"src=\"{basepath}")

    dir = os.path.dirname(dest_path)
    if dir:
        os.makedirs(dir, exist_ok=True)
    write_file_content(dest_path, template_content)

def generate_pages_recursive(basepath: str,
                             dir_path_content: pathlib.Path, 
                             template_path: pathlib.Path, 
                             dest_dir_path: pathlib.Path):
    
    dirs = os.listdir(dir_path_content)
    for dir in dirs:
        source_path = pathlib.Path(os.path.join(dir_path_content, dir))
        destination_path = pathlib.Path(os.path.join(dest_dir_path, dir))

        if os.path.isfile(source_path):
            generate_page(
                basepath,
                source_path, 
                template_path, 
                destination_path.with_suffix(".html")
                )
        else:
            generate_pages_recursive(basepath, source_path, template_path, destination_path)
