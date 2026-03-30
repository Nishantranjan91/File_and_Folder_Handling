#create a folder
from pathlib import Path
import os
def create_folder():
    try:
        name = input("please tell your folder name:-")
        p = Path(name)
        p.mkdir()
        print("folder created successfully")
    except Exception as err:
        print(f"Sorry and error occured as {err}")
def read_file_folder():
    p = Path("")     
    items = list(p.rglob('*')) 
    for i, v in enumerate(items):
        print(f"{i+1}:{v}")




print("Options: - ")
print("1. Create a folder")
print("2. Read files and folders")
print("3. Update the folder")
print("4. Delete the folder")
choice = int(input("Please choose your option"))
if choice == 1:
    create_folder()
if choice == 2:
    read_file_folder()
