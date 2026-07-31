#!/usr/bin/python3

from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

text_map = {
    TextType.TEXT: lambda textnode: LeafNode(None, textnode.text, None),
    TextType.BOLD: lambda textnode: LeafNode("b", textnode.text, None),
    TextType.ITALIC: lambda textnode: LeafNode("i", textnode.text, None),
    TextType.CODE: lambda textnode: LeafNode("code", textnode.text, None),
    TextType.LINK: lambda textnode: LeafNode("a", textnode.text, {"href": textnode.url}),
    TextType.IMAGE: lambda textnode: LeafNode("img", "", {"src": textnode.url, "alt": textnode.text}),
}

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if isinstance(other, TextNode):
            return (self.text == other.text and
                    self.text_type == other.text_type and
                    self.url == other.url)
        return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    return text_map[text_node.text_type](text_node)