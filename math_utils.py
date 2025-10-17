import math

def square_root(x):
    if x < 0:
        raise ValueError("Cannot calculate square root of negative")
    return math.sqrt(x)
