import questionary
import re
from .decomposers import parser

def get_maths():       
    ask = questionary.text(
        message = "What is your calculation?"
        ).ask()

    return ask

def divider(input):
    if "(" in input:
        raise Exception("Parentheses not yet supported")

    def small_pieces(remainder, carryover=0):

        if len(re.findall(r'[+\-]',remainder)) == 1:
            fin_res = parser(remainder) + carryover
            print(f"Final Restuls: {fin_res}")
            return fin_res

        if len(re.findall(r'[+\-]',remainder)) > 1:
            second_op = list(re.finditer(r'[+\-]',remainder))
            
            left = remainder[:second_op[1].start()]
            right = remainder[second_op[1].start():]
            print(f'Initial Calculation: {left}')
            print(f'Remainder: {right}')

            int_res = parser(left) + carryover
            small_pieces(right, int_res)
            

    small_pieces(input)

if __name__ == "__main__":
    question = get_maths()
    print(question)
    divider(question)