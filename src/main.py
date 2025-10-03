import os
import shutil

from leafnode import LeafNode
from textnode import TextNode, TextType

def main():
    text_node = TextNode("asdf", TextType.TEXT, "www.test.com")
    print(text_node)
    copy_static("static", "public")

def copy_static(source_dir, dest_dir):
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)

    os.mkdir(dest_dir)
    
    def recursive_copy(src, dst):
        for item in os.listdir(src):
            src_path = os.path.join(src, item)
            dst_path = os.path.join(dst, item)
            
            if os.path.isfile(src_path):
                shutil.copy(src_path, dst_path)
                print(f"Copied: {src_path} to {dst_path}")
            else:
                os.mkdir(dst_path)
                recursive_copy(src_path, dst_path)
    
    recursive_copy(source_dir, dest_dir)

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise Exception("title not found")

main()

