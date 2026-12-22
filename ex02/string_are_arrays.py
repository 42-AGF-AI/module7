#!/usr/bin/env python3

import sys

if len(sys.argv) == 2:
    text = sys.argv[1]
    found = False

    for character in text:
        if character == "z":
            print("z", end="")
            found = True

    if not found:
        print("none")
    else:
        print()
else:
    print("none")
