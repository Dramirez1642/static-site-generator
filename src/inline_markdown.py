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
