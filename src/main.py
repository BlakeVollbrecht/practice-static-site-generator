import os
import shutil

from block_markdown import markdown_to_html_node
from leafnode import LeafNode
from textnode import TextNode, TextType

def main():
    copy_static("static", "public")
    generate_page("content/index.md", "template.html", "public/index.html")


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

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    markdown = ""
    with open(from_path, "r") as source_file:
        markdown = source_file.read()

    template = ""
    with open(template_path, "r") as template_file:
        template = template_file.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    output = template.replace("{{ Title }}", title).replace("{{ Content }}", html)

    dest_directories = os.path.dirname(dest_path)
    os.makedirs(dest_directories, exist_ok=True)
    with open(dest_path, "w") as file:
        file.write(output)

main()

