#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    for parameter in sys.argv[1:]:
        if len(parameter) >= 3 and parameter.find("ism", len(parameter) - 3) == len(parameter) - 3:
            continue

        print(parameter + "ism")
else:
    print("none")
