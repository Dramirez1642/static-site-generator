#!/usr/bin/python3

from enum import Enum
import re
from htmlnode import HtmlNode

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown):
    """Converts a raw markdown string into a list of inline markdown blocks.

    Args:
        markdown (str): The input markdown string.

    Returns:
        list[String]: A list of strings representing the parsed markdown.
    """
    blocks = markdown.split("\n\n")
    blocks = [block.strip() for block in blocks]
    blocks = [block for block in blocks if block]  # Remove empty blocks
    return blocks

def block_to_block_type(block):
    """Determines the type of a markdown block.

    Args:
        block (str): The input markdown block.

    Returns:
        BlockType: The type of the markdown block.
    """
    split_block = block.split("\n")

    
    if re.match("^#{1,6} ", block):
        return BlockType.HEADING
    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    elif all(line.startswith(">") for line in split_block):
        return BlockType.QUOTE
    elif all(line.startswith("- ") for line in split_block):
        return BlockType.UNORDERED_LIST
    elif all(line.startswith(str(i+1) + ". ") for i, line in enumerate(split_block)):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

# def markdown_to_html_node(markdown):
#     """Converts a raw markdown string into an HTML node.

#     Args:
#         markdown (str): The input markdown string.

#     Returns:
#         str: The HTML representation of the markdown.
#     """
#     nodes = []
#     blocks = markdown_to_blocks(markdown)
#     for block in blocks:
#         block_type = block_to_block_type(block)
