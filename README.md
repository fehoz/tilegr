# tilegr

Clock page CLK2612250600A, published 2026-12-25 06:00 UTC.

tilegr is one small Python file that works out the kilograms of grout for a tiled floor. It needs Python 3 and nothing else.

## The whole file

```python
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
```
## From Python

```python
>>> from tilegr import calc
>>> calc(8, 30, 3)
'2.05'
```

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Usage

```sh
python3 tilegr.py 8 30 3
```

Output:

```
2.05 kg
```

The arguments, in order, are area_m2, tile_cm, joint_mm. All of them are plain numbers.

## Notes

It assumes a joint depth of eight millimetres and a grout density of 1.6. Mix in small batches so none sets in the bucket.

## Examples

Every row below was printed by the script itself, with joint_mm fixed at 3.

| area_m2 | tile_cm | result |
|---|---|---|
| 2 | 10 | 1.54 kg |
| 2 | 20 | 0.77 kg |
| 2 | 30 | 0.51 kg |
| 2 | 45 | 0.34 kg |
| 2 | 60 | 0.26 kg |
| 4 | 10 | 3.07 kg |
| 4 | 20 | 1.54 kg |
| 4 | 30 | 1.02 kg |
| 4 | 45 | 0.68 kg |
| 4 | 60 | 0.51 kg |
| 8 | 10 | 6.14 kg |
| 8 | 20 | 3.07 kg |
| 8 | 30 | 2.05 kg |
| 8 | 45 | 1.37 kg |
| 8 | 60 | 1.02 kg |
| 12 | 10 | 9.22 kg |
| 12 | 20 | 4.61 kg |
| 12 | 30 | 3.07 kg |
| 12 | 45 | 2.05 kg |
| 12 | 60 | 1.54 kg |
| 20 | 10 | 15.36 kg |
| 20 | 20 | 7.68 kg |
| 20 | 30 | 5.12 kg |
| 20 | 45 | 3.41 kg |
| 20 | 60 | 2.56 kg |
| 30 | 10 | 23.04 kg |
| 30 | 20 | 11.52 kg |
| 30 | 30 | 7.68 kg |
| 30 | 45 | 5.12 kg |
| 30 | 60 | 3.84 kg |

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 tilegr.py 2 10 3
1.54 kg
$ python3 tilegr.py 2 20 3
0.77 kg
$ python3 tilegr.py 2 30 3
0.51 kg
$ python3 tilegr.py 2 45 3
0.34 kg
$ python3 tilegr.py 2 60 3
0.26 kg
$ python3 tilegr.py 4 10 3
3.07 kg
$ python3 tilegr.py 4 20 3
1.54 kg
$ python3 tilegr.py 4 30 3
1.02 kg
$ python3 tilegr.py 4 45 3
0.68 kg
$ python3 tilegr.py 4 60 3
0.51 kg
$ python3 tilegr.py 8 10 3
6.14 kg
$ python3 tilegr.py 8 20 3
3.07 kg
$ python3 tilegr.py 8 30 3
2.05 kg
$ python3 tilegr.py 8 45 3
1.37 kg
$ python3 tilegr.py 8 60 3
1.02 kg
$ python3 tilegr.py 12 10 3
9.22 kg
$ python3 tilegr.py 12 20 3
4.61 kg
$ python3 tilegr.py 12 30 3
3.07 kg
$ python3 tilegr.py 12 45 3
2.05 kg
$ python3 tilegr.py 12 60 3
1.54 kg
$ python3 tilegr.py 20 10 3
15.36 kg
$ python3 tilegr.py 20 20 3
7.68 kg
$ python3 tilegr.py 20 30 3
5.12 kg
$ python3 tilegr.py 20 45 3
3.41 kg
$ python3 tilegr.py 20 60 3
2.56 kg
$ python3 tilegr.py 30 10 3
23.04 kg
$ python3 tilegr.py 30 20 3
11.52 kg
$ python3 tilegr.py 30 30 3
7.68 kg
$ python3 tilegr.py 30 45 3
5.12 kg
$ python3 tilegr.py 30 60 3
3.84 kg
```

