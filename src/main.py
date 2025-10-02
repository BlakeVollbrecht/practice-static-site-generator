from leafnode import LeafNode
from textnode import TextNode, TextType

def main():
    text_node = TextNode("asdf", TextType.TEXT, "www.test.com")
    print(text_node)

main()

