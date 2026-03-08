import re 
from calculations.operations import addition, multiplication, subtraction, division

def parser(raw: str):
    """
    View the raw inputs from the user query, and
    decompose them into the key numerical values,
    and the operating symbols.
    """
    
    location = re.search(r'[+\-*/%]',raw)
    op_pos = location.span()[0]

    x = int(raw[:op_pos].strip())
    y = int(raw[op_pos + 1:].strip())
    op = raw[op_pos]
    
    inputs = (x,y,op)
    return orchestrator(inputs)

def orchestrator(input: tuple):
    """
    Take the raw inputs from our user query, decomposed
    into the relevant numbers and operations, and decide
    which operating function should actually take the request
    """
    x, y, op = input

    if op == '+':
        return (addition(input[0], input[1]))

    elif op == '*':
        return (multiplication(input[0], input[1]))

    elif op == '-':
        return (subtraction(input[0], input[1]))

    elif op == '/':
        return (division(input[0], input[1]))

    else:
        raise Exception("This operation is currently not yet supported.")