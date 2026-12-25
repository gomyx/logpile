# logpile

Clock page CLK2612251030A, published 2026-12-25 10:30 UTC.

Sellers and buyers argue about firewood mostly because one means stacked and the other means loose.

Need the cubic metres of firewood in a stacked pile? `logpile.py` does that sum using nothing beyond a stock Python 3.

## Table

For a quick lookup without running `logpile`, scan the grid below, holding log_cm at 33.

| length_m | height_m | logpile says |
|---|---|---|
| 1 | 0.8 | 0.26 cubic metres stacked |
| 1 | 1 | 0.33 cubic metres stacked |
| 1 | 1.2 | 0.4 cubic metres stacked |
| 1 | 1.5 | 0.49 cubic metres stacked |
| 1 | 1.8 | 0.59 cubic metres stacked |
| 2 | 0.8 | 0.53 cubic metres stacked |
| 2 | 1 | 0.66 cubic metres stacked |
| 2 | 1.2 | 0.79 cubic metres stacked |
| 2 | 1.5 | 0.99 cubic metres stacked |
| 2 | 1.8 | 1.19 cubic metres stacked |
| 3 | 0.8 | 0.79 cubic metres stacked |
| 3 | 1 | 0.99 cubic metres stacked |
| 3 | 1.2 | 1.19 cubic metres stacked |
| 3 | 1.5 | 1.49 cubic metres stacked |
| 3 | 1.8 | 1.78 cubic metres stacked |
| 4 | 0.8 | 1.06 cubic metres stacked |
| 4 | 1 | 1.32 cubic metres stacked |
| 4 | 1.2 | 1.58 cubic metres stacked |
| 4 | 1.5 | 1.98 cubic metres stacked |
| 4 | 1.8 | 2.38 cubic metres stacked |
| 6 | 0.8 | 1.58 cubic metres stacked |
| 6 | 1 | 1.98 cubic metres stacked |
| 6 | 1.2 | 2.38 cubic metres stacked |
| 6 | 1.5 | 2.97 cubic metres stacked |
| 6 | 1.8 | 3.56 cubic metres stacked |

## About the numbers

This is stacked volume, air gaps included. Loose tipped loads of the same wood take up noticeably more room.

## Source

The listing for `logpile.py` in full:

```python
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
```
## Run it

From the folder holding `logpile.py`, type:

```sh
python3 logpile.py 3 1.2 33
```

You should see this from `logpile`:

```
1.19 cubic metres stacked
```

The order is length_m, height_m, log_cm; decimals are fine.

## From Python

Inside a program, `logpile.calc` hands back a value without the label:

```python
>>> from logpile import calc
>>> calc(3.0, 1.2, 33.0)
1.19
```

## Behaviour

There are no options or config files for `logpile`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

## Terminal session

What a terminal shows when `logpile` is run over those inputs.

```console
$ python3 logpile.py 1 0.8 33
0.26 cubic metres stacked
$ python3 logpile.py 1 1 33
0.33 cubic metres stacked
$ python3 logpile.py 1 1.2 33
0.4 cubic metres stacked
$ python3 logpile.py 1 1.5 33
0.49 cubic metres stacked
$ python3 logpile.py 1 1.8 33
0.59 cubic metres stacked
$ python3 logpile.py 2 0.8 33
0.53 cubic metres stacked
$ python3 logpile.py 2 1 33
0.66 cubic metres stacked
$ python3 logpile.py 2 1.2 33
0.79 cubic metres stacked
$ python3 logpile.py 2 1.5 33
0.99 cubic metres stacked
$ python3 logpile.py 2 1.8 33
1.19 cubic metres stacked
$ python3 logpile.py 3 0.8 33
0.79 cubic metres stacked
$ python3 logpile.py 3 1 33
0.99 cubic metres stacked
$ python3 logpile.py 3 1.2 33
1.19 cubic metres stacked
$ python3 logpile.py 3 1.5 33
1.49 cubic metres stacked
$ python3 logpile.py 3 1.8 33
1.78 cubic metres stacked
$ python3 logpile.py 4 0.8 33
1.06 cubic metres stacked
$ python3 logpile.py 4 1 33
1.32 cubic metres stacked
$ python3 logpile.py 4 1.2 33
1.58 cubic metres stacked
$ python3 logpile.py 4 1.5 33
1.98 cubic metres stacked
$ python3 logpile.py 4 1.8 33
2.38 cubic metres stacked
$ python3 logpile.py 6 0.8 33
1.58 cubic metres stacked
$ python3 logpile.py 6 1 33
1.98 cubic metres stacked
$ python3 logpile.py 6 1.2 33
2.38 cubic metres stacked
$ python3 logpile.py 6 1.5 33
2.97 cubic metres stacked
$ python3 logpile.py 6 1.8 33
3.56 cubic metres stacked
```

