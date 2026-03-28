import pathlib

from copystatic import *
from process import *

def main():
    migrate_static_public(pathlib.Path("static"), pathlib.Path("public"))

    generate_pages_recursive(
        pathlib.Path("content"), 
        pathlib.Path("template.html"), 
        pathlib.Path("public")
    )

main()