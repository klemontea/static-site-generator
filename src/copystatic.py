import os
import pathlib
import shutil

def migrate_static_public(source: pathlib.Path, destination: pathlib.Path):
    print(f"migrate_static_public with params: source: {source}, destination: {destination}")
    if os.path.exists(destination):
        print(f"destination path exist! Deleting...")
        shutil.rmtree(destination)

    os.mkdir(destination)
    dirs = os.listdir(source)
    for dir in dirs:
        print(f"dir: {dir}")
        source_content = os.path.join(source, dir)
        destination_content = os.path.join(destination, dir)
        print(f"source_content: {source_content}, destination_content: {destination_content}")

        if os.path.isfile(source_content):
            print("content is a file! Copying...")
            shutil.copy(source_content, destination_content)
        else:
            print("content is a directory! Recursing...")
            migrate_static_public(source_content, destination_content)
