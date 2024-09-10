"""
- Class: CSC3511
- Section: 121
- Names: Gavin Jones

deg_to_rad implementation converts degrees to radians
"""
import math


def deg_to_rad(value):
    """
    - Converts degrees to radians
    :param int value: the value in degrees
    :return float: the value in radians
    """
    radians = value * (math.pi/180)
    return radians

print(deg_to_rad(50))
    