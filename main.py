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

# os.system(f'echo {libs}')


"""
liebs = None
i = 0

print("Hello this is virtual environment setup for python by NoSpaceWhy")
print("\n\n")

# get the dir
current_dir = Path.cwd()
print(f"Current Directory: \033[91m {current_dir}\033[0m")


# path setting
path = input("\nPlease Enter the path of the environment\n(else it will use the same folder of the main.py folder)\n:-")
if path.strip() == '' or os.path.exists(path) != True:
    # Change path to the parent directory
    path = current_dir
    os.system(f'echo creating in {path}')
else:
    os.system(f'echo creating in {path}')

# lists all the files in the dir
files = os.listdir(f'{path}')

# venv environment setting up
venv_name = input("Please Enter the venv environment name\n:-")

venv_file_exists = os.path.exists(venv_name)
if venv_file_exists == True:
    print("This venv folder name exists please again enter the name of the venv file.\n")
    venv_name = input("Please Enter the venv environment name\n:-")

# important
os.system(f'python3 -m venv {venv_name}')
os.system(f'source ./{venv_name}/bin/activate.fish')

# libs setting up
lib = input("Please Enter the libraries you want to install with the venv environment(It will use pip)\nif you want to add more libs just add a space in between each lib\n\033[91m now this does not downloads it only makes the requirements file\033[0m\n:-")
print("\nSetting up requirements.txt\n")

if lib.strip() == '':
    pass
else:
    libs = lib.split()
    
    requirements_file = "requirements.txt"
    # writes it into requirements.txt file
    for file in files:
        # print(file)
        if file == requirements_file:
            print("requirements.txt already found\n")
            requirements_file = "requirement.txt"
    # print(files)

    # while i == len(libs):
    #     liebs = libs[i]
    #     i+=1

    with open(f"{requirements_file}", "w") as file:
        file.write(f"{liebs}\n")

    os.system(f'pip3 install -r requirements.txt')

print("To add more in libs add the libs you want in the requirements.txt file and run 'pip install -r requirements.txt' \n")

# end
print("All Set, Happy coding!!")