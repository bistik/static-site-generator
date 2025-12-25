import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        p = HTMLNode(tag='p', value='This is a paragraph')
        a = HTMLNode(tag='a', value='This is a paragraph', props={'href': 'http://example.com'})
        div = HTMLNode(tag='div', children=[p])
        self.assertEqual(str(p), f"HTMLNode(p, This is a paragraph, [], {{}})")
        self.assertEqual(str(a), f"HTMLNode(a, This is a paragraph, [], {{'href': 'http://example.com'}})")
        self.assertEqual(str(div), f"HTMLNode(div, None, [{str(p)}], {{}})")

    def test_props_to_html(self):
        node = HTMLNode(tag='a', value='Link', props={'href': 'http://example.com', 'target': '_blank'})
        expected_html = ' href="http://example.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected_html)


if __name__ == "__main__":
    unittest.main()