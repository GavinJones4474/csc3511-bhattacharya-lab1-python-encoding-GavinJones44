"""
- Class: CSC3511
- Section: 121
- Names: Gavin Jones

sort implementation sorts a list
"""


def sort(input_list, direction):
    """
    - Sorts a list
    :param list input_list: the list to sort
    :param str direction: the direction to sort, 'asc', 'desc', or 'none'
    :return list: the sorted list
    """
    list_copy = input_list[:]
    arr_length = len(list_copy)
    if direction == "asc":
        for i in range(1, arr_length):
            key = list_copy[i]
            j = i - 1
            while j >= 0 and list_copy[j] > key:
                list_copy[j + 1] = list_copy[j]
                j -= 1
            list_copy[j + 1] = key
        return list_copy
    elif direction == "desc":
        for i in range(1, arr_length):
            key = list_copy[i]
            j = i - 1
            while j >= 0 and list_copy[j] < key:
                list_copy[j + 1] = list_copy[j]
                j -= 1
            list_copy[j + 1] = key
        return list_copy
    elif direction == "none":
        return list_copy

test_list = [3, 6, 4, 9, 7]
print(sort(test_list, "asc"))
print(sort(test_list, "desc"))
print(sort(test_list, "none"))