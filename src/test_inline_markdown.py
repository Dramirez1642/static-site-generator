#!/usr/bin/python3
import unittest
from inline_markdown import extract_markdown_images, extract_markdown_links, split_nodes_delimiter
from textnode import TextNode, TextType


class testSplitNodesDelimiter(unittest.TestCase):
    def test_split_bold_delimiter(self):
        node = TextNode("This is a **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_code_delimiter(self):
        node = TextNode("This is a `code` text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        node_split = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_italic_delimiter(self):
        node = TextNode("This is a _italic_ text", TextType.TEXT)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)
        node_split = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_uneven_delimiter(self):
        node = TextNode("This is an **uneven text", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_no_delimiter(self):
        node = TextNode("This is a text without delimiter", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("This is a text without delimiter", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_no_text_nodes(self):
        result = split_nodes_delimiter([], "**", TextType.BOLD)
        self.assertEqual(result, [])

    def test_multiple_delimiters(self):
        node = TextNode("This is **bold** and **another bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("another bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_nontext_with_text(self):
        bold_node = TextNode("bold", TextType.BOLD)
        node = TextNode("This is also a **bold** node", TextType.TEXT)
        nodes = [bold_node, node]
        result = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        node_split = [
            TextNode("bold", TextType.BOLD),
            TextNode("This is also a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" node", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_delimiter_at_start(self):
        node = TextNode("**bold** text at start", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("bold", TextType.BOLD),
            TextNode(" text at start", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_delimiter_at_end(self):
        node = TextNode("bold text at **end**", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("bold text at ", TextType.TEXT),
            TextNode("end", TextType.BOLD)
        ]
        self.assertEqual(result, node_split)

    def test_split_multiple_adjacent_delimiters(self):
        node = TextNode("This is **bold****and more bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        node_split = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode("and more bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_multiple_types_of_delimiters(self):
        node = TextNode("This is a **bold** and `code` text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        result = split_nodes_delimiter(result, "`", TextType.CODE)
        node_split = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        expected = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(extract_markdown_images(text), expected)
    
    def test_extract_markdown_links(self):
        text = "This is text with a [Google](https://www.google.com) link and a [GitHub](https://www.github.com) link"
        expected = [("Google", "https://www.google.com"), ("GitHub", "https://www.github.com")]
        self.assertEqual(extract_markdown_links(text), expected)

    def test_extract_markdown_images_no_images(self):
        text = "This is text with no images"
        expected = []
        self.assertEqual(extract_markdown_images(text), expected)

    def test_extract_markdown_links_no_links(self):
        text = "This is text with no links"
        expected = []
        self.assertEqual(extract_markdown_links(text), expected)

    def test_extract_markdown_images_and_links(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) image and a [Google](https://www.google.com) link"
        expected_images = [("rick roll", "https://i.imgur.com/aKaOqIh.gif")]
        expected_links = [("Google", "https://www.google.com")]
        self.assertEqual(extract_markdown_images(text), expected_images)
        self.assertEqual(extract_markdown_links(text), expected_links)
