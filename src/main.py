import os
import shutil

from copystatic import copy_files_recursive
from textnode import TextNode

dir_path_static = "./static"
dir_path_public = "./public"


def main():
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)
    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)

    node = TextNode("This is a text node", "bold", "https://www.boot.dev")
    print(node)


if __name__ == "__main__":
    main()
