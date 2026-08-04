#!/usr/bin/python3
import unittest
from inline_markdown import extract_markdown_images, extract_markdown_links, \
    split_nodes_delimiter, split_nodes_image, split_nodes_link, text_to_textnodes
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

class TestSplitNodes(unittest.TestCase):
    def test_split_nodes_image(self):
        image_node = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_link(self):
        link_node = TextNode("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with a link ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and ", TextType.TEXT),
            TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_links_with_only_images(self):
        link_node = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_images_with_only_links(self):
        image_node = TextNode("This is text with a [Google](https://www.google.com) link and a [GitHub](https://www.github.com) link", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with a [Google](https://www.google.com) link and a [GitHub](https://www.github.com) link", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_images_with_no_images(self):
        image_node = TextNode("This is text with no images", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with no images", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_links_with_no_links(self):
        link_node = TextNode("This is text with no links", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with no links", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_images_with_image_at_end(self):
        image_node = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png")
        ]
        self.assertEqual(result, node_split)
    def test_split_nodes_links_with_link_at_end(self):
        link_node = TextNode("This is text with a link to [Google](https://www.google.com)", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with a link to ", TextType.TEXT),
            TextNode("Google", TextType.LINK, "https://www.google.com")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_images_adjacent_no_space(self):
        image_node = TextNode("This is text with an ![image](https://i.imgur.com/123456.png)![image](https://i.imgur.com/ABCDXYZ.png)", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/123456.png"),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/ABCDXYZ.png")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_images_adjacent_space(self):
        image_node = TextNode("This is text with an ![image](https://i.imgur.com/123456.png) ![image](https://i.imgur.com/ABCDXYZ.png)", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/123456.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/ABCDXYZ.png")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_links_adjacent_no_space(self):
        link_node = TextNode("This is text with a link to [Google](https://www.google.com)[GitHub](https://www.github.com)", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with a link to ", TextType.TEXT),
            TextNode("Google", TextType.LINK, "https://www.google.com"),
            TextNode("GitHub", TextType.LINK, "https://www.github.com")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_links_adjacent_space(self):
        link_node = TextNode("This is text with a link to [Google](https://www.google.com) [GitHub](https://www.github.com)", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("This is text with a link to ", TextType.TEXT),
            TextNode("Google", TextType.LINK, "https://www.google.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("GitHub", TextType.LINK, "https://www.github.com")
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_image_at_beginning(self):
        image_node = TextNode("![image](https://i.imgur.com/zjjcJKZ.png) is at the beginning", TextType.TEXT)
        result = split_nodes_image([image_node])
        node_split = [
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" is at the beginning", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_split_nodes_link_at_beginning(self):
        link_node = TextNode("[Google](https://www.google.com) is at the beginning", TextType.TEXT)
        result = split_nodes_link([link_node])
        node_split = [
            TextNode("Google", TextType.LINK, "https://www.google.com"),
            TextNode(" is at the beginning", TextType.TEXT)
        ]
        self.assertEqual(result, node_split)

    def test_non_text_node(self):
        bold_node = TextNode("[Docs](https://docs.example)", TextType.BOLD)
        result = split_nodes_link([bold_node])
        node_split = [
            TextNode("[Docs](https://docs.example)", TextType.BOLD)
        ]
        self.assertEqual(result, node_split)

class testTextToTextNodes(unittest.TestCase):
    def test_plain_string(self):
        text = "This is a plain string with no formatting."
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is a plain string with no formatting.", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_with_code(self):
        text = "This is a `code` snippet."
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" snippet.", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_with_italic(self):
        text = "This is an _italic_ text."
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text.", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_with_bold(self):
        text = "This is a **bold** text."
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text.", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes(self):
        text = "This is a **bold** text with a [link](https://www.example.com) and an ![image](https://i.imgur.com/zjjcJKZ.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text with a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://www.example.com"),
            TextNode(" and an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png")
        ]
        self.assertEqual(result, expected)

    def test_all_textnode_types(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev")
        ]