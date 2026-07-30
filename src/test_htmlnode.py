import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("p", "paragraph text example.", None, None)
        node2 = HTMLNode("p", "paragraph text example.", None, None)
        self.assertEqual(node, node2)
    
    def test_not_eq(self):
        node = HTMLNode("p", "paragraph text example.", None, None)
        node2 = HTMLNode("p", "paragraph text example but different.", None, None)
        self.assertNotEqual(node, node2)

    def test_all_none(self):
        node = HTMLNode()
        assert node.tag == None and node.value == None and node.children == None and node.props == None

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_eq(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        node2 = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node, node2)
    
    def test_not_eq(self):
        node = LeafNode("p", "This is a paragraph of text.")
        node2 = LeafNode("p", "This is a paragraph of different text.")
        self.assertNotEqual(node, node2)

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')
    
    def test_leaf_with_no_tag(self):
        node = LeafNode(None, "tagless text")
        self.assertEqual(node.to_html(), "tagless text")

    def test_leaf_with_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_to_html_with_greatgrandchildren(self):
        great_granchild_node = LeafNode("b", "Great Grandchild")
        grandchild_node = ParentNode("span", [great_granchild_node])
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><span><b>Great Grandchild</b></span></span></div>",
        )

    def test_to_html_with_tagless_child(self):
        child_node = LeafNode(None, "tagless child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div>tagless child</div>",
        )
    
    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()
    
    def test_to_html_with_no_tag(self):
        child_node = LeafNode("b", "tagless child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()


    