#!/usr/bin/python3

from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            nodes.append(old_node)
            continue
        parts = old_node.text.split(delimiter)
        if len(parts) % 2 != 1:
            raise ValueError("Delimiter split did not result in an odd number of parts")
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                nodes.append(TextNode(part, TextType.TEXT))
            else:
                nodes.append(TextNode(part, text_type))
    return nodes

def extract_markdown_images(text):
    """Extracts markdown images from the given text.

    Args:
        text (str): The input text containing markdown image syntax.

    Returns:
        list[tuple[str, str]]: A list of tuples where each tuple contains the alt text and the URL of an image.
    """

    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text):
    """Extracts markdown links from the given text.

    Args:
        text (str): The input text containing markdown link syntax.

    Returns:
        list[tuple[str, str]]: A list of tuples where each tuple contains the link text and the URL of a link.
    """

    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            nodes.append(old_node)
            continue
        props = extract_markdown_images(old_node.text)
        if not props:
            nodes.append(old_node)
            continue
        for prop in props:
            link_text, url = prop
            str_delim = f"![{link_text}]({url})"
            parts = old_node.text.split(str_delim, 1)
            if parts[0] != "":
                nodes.append(TextNode(parts[0], TextType.TEXT))
            nodes.append(TextNode(link_text, TextType.IMAGE, url))
            
            old_node = TextNode(parts[1], TextType.TEXT)
        if old_node.text != "":
            nodes.append(old_node)
    return nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            nodes.append(old_node)
            continue
        props = extract_markdown_links(old_node.text)
        if not props:
            nodes.append(old_node)
            continue
        for prop in props:
            link_text, url = prop
            str_delim = f"[{link_text}]({url})"
            parts = old_node.text.split(str_delim, 1)
            if parts[0] != "":
                nodes.append(TextNode(parts[0], TextType.TEXT))
            nodes.append(TextNode(link_text, TextType.LINK, url))

            old_node = TextNode(parts[1], TextType.TEXT)
        if old_node.text != "":
            nodes.append(old_node)
    return nodes


def text_to_textnodes(text):
    """Converts a string of text into a list of TextNode objects, handling markdown formatting.

    Args:
        text (str): The input text to be converted.

    Returns:
        list[TextNode]: A list of TextNode objects representing the parsed text.
    """
    delimiters = [
        ("**", TextType.BOLD),
        ("_", TextType.ITALIC),
        ("`", TextType.CODE),
    ]

    nodes = [TextNode(text, TextType.TEXT)]

    # Remove links and images first to avoid splitting them incorrectly
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    # Then loop over and split based on the delimiters
    for delimiter, text_type in delimiters:
        nodes = split_nodes_delimiter(nodes, delimiter, text_type)

    return nodes
