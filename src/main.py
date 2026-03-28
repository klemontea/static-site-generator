import pathlib
import sys

from copystatic import *
from process import *

def main():
    basepath = sys.argv[0] if sys.argv else "/"

    migrate_static_public(pathlib.Path("static"), pathlib.Path("docs"))

    generate_pages_recursive(
        basepath,
        pathlib.Path("content"), 
        pathlib.Path("template.html"), 
        pathlib.Path("docs")
    )

main()