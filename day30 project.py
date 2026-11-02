from pathlib import Path    #library
import os

def create_folder():
    name = input("tell your folder name: ")
    p = Path(name)

    if p.exists():
        print("this folder name already exists please try again")
        create_folder()
#ye tbhi call hoga jb already vo folder exist krega
    else:
        print("folder created successfully!")


        
print("press 1 - for creating a folder")
print("press 2 - for reading a folder")
print("press 3 - for updating a folder")
print("press 4 - for deleting a folder")
print("press 5 - for creating a file")
print("press 6 - for reading a file")
print("press 7 - for updating a file")
print("press 8 - for deleting a file")


res = int(input("tell your response:-"))

if res == 1:
    create_folder()