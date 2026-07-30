#!/usr/bin/python3

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("This method is not implemented.")
    
    def props_to_html(self):
        prop_str = ""
        for key, value in self.props:
            if prop_str:
                prop_str += " "
            prop_str += f'{key}="{value}"'
    
    def __repr__(self):
        print(f"HTMLNode ({self.tag}, {self.value}, {self.children}, {self.props}")
    
    def __eq__(self, other):
        if isinstance(other, HTMLNode):
            return (self.tag == other.tag and
                    self.value == other.value and
                    self.children == other.children and
                    self.props == other.props)
        return False
    
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
        
    def to_html(self):
        if self.value is None:
            raise ValueError("This leaf node has no value.")
        if not self.tag:
            return self.value
        element = ""
        # Add start with tag and props
        element += f"<{self.tag}"
        if self.props:
            for key, value in self.props.items():
                    element += f' {key}="{value}"'

        # Add text
        element += f">{self.value}"
        # Add closing tag
        element += f"</{self.tag}>"
        return element
    
    def __repr__(self):
        print(f"LeafNode ({self.tag}, {self.value}, {self.props}")
    

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Missing a tag.")
        if not self.children:
            raise ValueError("Missing children.")
        html_str = ""
        html_str += f"<{self.tag}>"
        if self.props:
            for key, value in self.props.items():
                    element += f' {key}="{value}"'
        for child in self.children:
            child_str = child.to_html()
            html_str += child_str
        
        html_str += f"</{self.tag}>"
        return html_str

        # since we're given a parent node with children
        # Create the empty string 
        # Add the parent starting tag 