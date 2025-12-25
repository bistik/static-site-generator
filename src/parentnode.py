from htmlnode import HTMLNode
from leafnode import LeafNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, value=None, children=children, props=props)
    
    def to_html(self):
        if not self.tag:
            raise ValueError("Tag must be defined for ParentNode")
        if len(self.children) == 0:
            raise ValueError("Children must be defined for ParentNode")
        props_html = self.props_to_html()
        children_html_list = []

        for child in self.children:
            children_html_list.append(child.to_html())

        return f'<{self.tag}{props_html}>{"".join(children_html_list)}</{self.tag}>'
    
    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"