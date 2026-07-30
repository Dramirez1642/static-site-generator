#!/usr/bin/python3

import re

# Suppose this is a good a file as any to begin making good comments as practice.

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







# text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
# print(extract_markdown_images(text))
# # [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]