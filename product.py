import os
from colorama import Fore, init

init(autoreset=True)

# Clear screen + set title + set console size (Windows)
if os.name == "nt":
    os.system("cls")
    os.system("title Max88")
    # 35,11 น่าจะหมายถึง cols=35 lines=11
    os.system("mode con: cols=35 lines=11")
else:
    # mac/linux: clear + set terminal title (อาจขึ้นกับเทอร์มินัล)
    os.system("clear")
    print("\033]0;Max88\007", end="")

print(f"""{Fore.LIGHTBLACK_EX}
  _  _  _____      __  _____ ___    ___ ___  _ __      _____ 
 | || |/ _ \\ \\    / / |_   _/ _ \\  | __/ _ \\| |\\ \\    / / __|
 | __ | (_) \\ \\/\\/ /    | || (_) | | _| (_) | |_\\ \\/\\/ /| _| 
 |_||_|\\___/ \\_/\\_/     |_| \\___/  |_| \\___/|____\\_/\\_/ |___|
""")

def Cat():
    print("ohio")

def Dog():
    print("hiohi")

print("1) Cat")
print("2) Dog")
k = input("Select Function: ").strip()

if k == "1":
    Cat()
elif k == "2":
    Dog()
else:
    print("Invalid choice (เลือกได้เฉพาะ 1 หรือ 2)")
