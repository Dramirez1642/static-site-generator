

import unittest
from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks

class TestMarkdownToBlocks(unittest.TestCase):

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

    def test_markdown_to_blocks_with_images_and_links(self):
        md = """
This is a paragraph with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://www.example.com)
This is another paragraph with an ![image](https://i.imgur.com/3elNhQu.png) and a [link](https://www.example.org) on a new line

- This is a list
- with items
- with a [link](https://www.example.net) and an ![image](https://i.imgur.com/ABCDXYZ.png)
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is a paragraph with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://www.example.com)\nThis is another paragraph with an ![image](https://i.imgur.com/3elNhQu.png) and a [link](https://www.example.org) on a new line",
                "- This is a list\n- with items\n- with a [link](https://www.example.net) and an ![image](https://i.imgur.com/ABCDXYZ.png)",
            ]
        )

    def test_markdown_to_blocks_with_nothing(self):
        md = """"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

class TestBlockToBlockType(unittest.TestCase):
    def test_markdown_paragraph_only(self):
        block = "This is a paragraph with **bold** text and _italic_ text."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_markdown_heading_one(self):
        block = "# This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_heading_two(self):
        block = "## This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_heading_three(self):
        block = "### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_heading_four(self):
        block = "#### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_heading_five(self):
        block = "##### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_heading_six(self):
        block = "###### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_markdown_incorrect_heading(self):
        block = "####### This is not a heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_markdown_code_block(self):
        block = "```\nThis is a code block\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_incorrect_markdown_code_block(self):
        block = "```\nThis is not a code block"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_markdown_quote_block(self):
        block = "> This is a quote\n> with multiple lines"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_markdown_incorrect_quote_block(self):
        block = "> This is not a quote\nThis is a paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_markdown_unordered_list_block(self):
        block = "- This is an unordered list\n- with multiple items"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_markdown_incorrect_unordered_list_block(self):
        block = "- This is not an unordered list\nThis is a paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_markdown_ordered_list_block(self):
        block = "1. This is an ordered list\n2. with multiple items"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_markdown_incorrect_ordered_list_block(self):
        block = "1. This is not an ordered list\nThis is a paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)