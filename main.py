# GOAL:-
# make a Venv setup file that is CLI based

import os
from pathlib import Path
"""
# docs for os lib
# Executes a system command
os.system(f'echo {venv_name}')

current_dir = os.getcwd()

# # Example with ANSI escape codes
# print("\033[91mThis is red text\033[0m")
# print("\033[92mThis is green text\033[0m")
# print("\033[93mThis is yellow text\033[0m")

"""

print("Hello this is virtual environment setup for python by NoSpaceWhy")
print("\n\n")

# get the dir
current_dir = Path.cwd()
print(f"Current Directory: \033[91m {current_dir}\033[0m")


# path setting
path = input("\nPlease Enter the path of the environment\n(else it will use the parent folder of the main.py folder)\n:-")
if path.strip() == '' or os.path.exists(path) != True:
    parent_dir = current_dir.parent
    # Change path to the parent directory
    path = parent_dir
    os.system(f'echo creating in {path}')
else:
    os.system(f'echo creating in {path}')

# lists all the files in the dir
files = os.listdir(f'{path}')

# venv environment setting up
venv_name = input("Please Enter the venv environment name\n:-")


os.system(f'echo python3 -m venv {venv_name}')
os.system(f'echo source ./{venv_name}/bin/activate.fish')


# libs setting up
libs = input("Please Enter the libraries you want to install with the venv environment(It will use pip)\n:-")
print("\nSetting up requirements.txt\n")
# os.system(f'echo {libs}')


# writes it into requirements.txt file
for file in files:
    # print(file)
    if file == 'requirements.txt':
        print("requirements.txt already found\n")
# print(files)

with open("requirements.txt", "w") as file:
    file.write(f"{libs}\n")

print("add more in the requirements.txt file by editing it and running pip install -r requirements.txt")

# end
print("All Set, Happy coding!!")