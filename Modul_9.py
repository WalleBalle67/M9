import os
import time
import msvcrt

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

os.system('cls')

print(bcolors.CYAN + "===================================" + bcolors.DEFAULT)
print(bcolors.GREEN + " VÄLKOMMEN TILL MITT FÄRGPROGRAM!" + bcolors.DEFAULT)
print(bcolors.CYAN + "===================================" + bcolors.DEFAULT)
print(bcolors.YELLOW + "\nProgrammet laddar. Vänligen vänta..." + bcolors.DEFAULT)

time.sleep(3)

os.system('cls')

print(bcolors.GREEN + "Laddning färdig!" + bcolors.DEFAULT)

print(bcolors.RED + "\nTryck på vilken tangent som helst för att stänga..." + bcolors.DEFAULT)
msvcrt.getwch()

os.system('cls')