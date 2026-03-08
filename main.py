import re
import questionary
from helpers.decomposers import parser, orchestrator
from helpers.prioritising import divider

def calculator():
    while True:
        command = input("calculate>\x20")

        if command.lower() in (".help","help","-h","--help"):
            print("Type in your mathematical equation")
            continue

        if command.lower() == ".exit":
            break

        math_symbols = re.findall(r'[+\-*/%]',command)
        
        if len(math_symbols) == 0:
            if re.match(r'^\d+$',command.strip()):
                print(float(command.strip()))
            else:
                print("Please submit a valid operation")

        elif len(math_symbols) > 1:
            divider(command)
        #    print(f'\n' + 80*"=")
        #    print("‼️ [WARNING] Please limit to one operation at a time")
        #    print(80*"=" + f'\n')
        
        else:
            parser(command)

if __name__ == "__main__":
    calculator()