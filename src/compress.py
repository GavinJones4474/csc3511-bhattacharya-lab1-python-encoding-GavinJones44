"""
- Class: CSC3511
- Section: 121
- Names: Gavin Jones

compress implementation compresses a string
"""


def compress(input_str):
    """
    - Compresses a string
    :param str input_str: the string to compress
    :return str: the compressed value of the string
    """
    str_list = list(input_str)
    count_list = []
    unique = list(dict.fromkeys(str_list))
    for i in unique:
        count = 0
        count = str_list.count(i)
        count_list.append(count)
        count_list.append(i)
    new_str = ''.join(map(str, count_list))
    return new_str

print(compress("abbbcccccddd"))