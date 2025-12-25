from leafnode import LeafNode
from textnode import TextType

leaf_node_map = {
    TextType.TEXT: lambda node: LeafNode(None, node.text),
    TextType.PARAGRAPH: lambda node: LeafNode('p', node.text),
    TextType.HEADER: lambda node: LeafNode('h1', node.text),
    TextType.BOLD: lambda node: LeafNode('b', node.text),
    TextType.ITALIC: lambda node: LeafNode('i', node.text),
    TextType.CODE: lambda node: LeafNode('code', node.text),
}

leaf_node_link_map = {
    TextType.LINK: lambda node, url: LeafNode('a', node.text, props={'href': url}),
    TextType.IMAGE: lambda node, url: LeafNode('img', '', props={'src': url, 'alt': node.text}),
}

def text_node_to_html_node(text_node):  
    if text_node.text_type not in leaf_node_map and text_node.text_type not in leaf_node_link_map:
        raise Exception(f"Unsupported TextType: {text_node.text_type}")
    if text_node.text_type in leaf_node_link_map:
        return leaf_node_link_map[text_node.text_type](text_node, text_node.url)
    return leaf_node_map[text_node.text_type](text_node)