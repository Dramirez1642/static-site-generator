#!/usr/bin/python3

from textnode import TextNode

def main():
    text = "This is some anchor text"
    text_type = "link"
    url = "https://www.boot.dev"
    my_node = TextNode(text, text_type, url)

    my_node.__repr__()

if __name__ == "__main__":
    main()
