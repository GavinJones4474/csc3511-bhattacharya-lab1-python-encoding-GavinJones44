"""
- Class: CSC3511
- Section: 121
- Names: Gavin Jones

str_to_hex converts a string to hexadecimal and prints the value
"""


def str_to_hex(input_str):
    """
    - Converts a sting to hexadecimal and prints the value
    :param str input_str: the string value
    """
    ascii_values = [ord(i) for i in input_str]
    hex_values = [hex(value) for value in ascii_values]
    values_list = [j[2:] for j in hex_values]
    final_hex = ' '.join(map(str, values_list))
    return final_hex

print(str_to_hex("aamm"))

    