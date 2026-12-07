import os

def print_file_size(filename):
    if not os.path.isfile(filename):
        raise TypeError("not file")
    size=os.path.getsize(filename)
    print(f"{filename} {size} Bytes")

name=input("Enter the file name: ")

try:
    print_file_size(name)
except TypeError as err:
    print(f"TypeError:{err}")