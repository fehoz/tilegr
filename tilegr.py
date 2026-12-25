#!/usr/bin/env python3
"""tilegr: kilograms of grout for a tiled floor."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: area_m2, tile_cm, joint_mm."""
    return round(a*2*(b*10)/((b*10)**2)*c*8*1.6,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: tilegr.py area_m2 tile_cm joint_mm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "kg")
