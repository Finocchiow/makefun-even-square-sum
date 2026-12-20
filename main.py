#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum.

Reads the one line of integers from /input/<id>.in (the only file in
/input) and writes the sum of the squares of the even integers to
/output/<id>.out. Exact big-integer arithmetic; parity is read from
each token's last digit so odd integers (up to 1,000 digits) are never
converted. Standard library only, deterministic.
"""
import os
import sys

sys.set_int_max_str_digits(0)


def solve(data: bytes) -> int:
    total = 0
    for tok in data.split():
        if tok[-1:] in b"02468":
            n = int(tok)
            total += n * n
    return total


def main() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
