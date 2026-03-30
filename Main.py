from pathlib import Path
import os
def create_folder():
    name = input("please tell your folder name:-")
    p = Path(name)
    p.mkdir()
print("Options: - ")
print("1. Create a folder")
print("2. Read files and folders")
print("3. Update the folder")
print("4. Delete the folder")
choice = int(input("Please choose your option"))
if choice == 1:
    create_folder()