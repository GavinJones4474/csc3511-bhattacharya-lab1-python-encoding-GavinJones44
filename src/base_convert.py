"""
- Class: CSC3511
- Section: 121
- Names: Gavin Jones

base_convert implementation converts a number in base 10 to another base and prints the value
"""


def base_convert(value, new_base):
    """
    - Converts a number in base 10 to another base
    :param int value: the value to convert
    :param int new_base: the new base for the number
    """
    rem = value%new_base
    quo = value//new_base
    remainders = []
    remainders.append(rem)
    while quo > 0:
        rem = quo%new_base
        quo = quo//new_base
        remainders.append(rem)
    remainders.reverse()
    base2 = ''.join(map(str, remainders))
    base2 = int(base2)
    return base2

sol = base_convert(312, 2)
print(sol)
