#!/usr/bin/env python3
"""logpile: cubic metres of firewood in a stacked pile."""
import sys


def calc(length_m, height_m, log_cm):
    """logpile takes length_m, height_m, log_cm."""
    return round(length_m*height_m*log_cm/100, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: logpile.py length_m height_m log_cm")
    logpile_in = [float(x) for x in sys.argv[1:]]
    print(calc(*logpile_in), "cubic metres stacked")
