def addition(x: float, y: float) -> float:
    print("\n" + 80 * "=")
    print(f"Summing {x} of type {type(x)} and {y} of type {type(y)}")
    print(80 * "=" + "\n")
    
    return x+y


def multiplication(x: float, y: float) -> float:
    print("\n" + 80 * "=")
    print(f"Multiplying {x} of type {type(x)} and {y} of type {type(y)}")
    print(80 * "=" + "\n")
    
    return x*y


def subtraction(x: float, y: float) -> float:
    print("\n" + 80 * "=")
    print(f"Removing {y} of type {type(y)} fron {x} of type {type(x)}")
    print(80 * "=" + "\n")
    
    return x-y


def division(x: float, y: float) -> float:
    if y == 0:
        return "Cannot divide by 0. Please submit an eligible request"
    
    print("\n" + 80 * "=")
    print(f"Dividing {x} of type {type(x)} by {y} of type {type(y)}")
    print(80 * "=" + "\n")
    
    return x/y