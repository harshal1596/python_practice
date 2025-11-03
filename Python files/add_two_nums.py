import sys
from typing import Union

#!/usr/bin/env python3
"""
add_two_nums.py

Simple utility to add two numbers. Usage:
    - Interactive: run and follow prompts
    - CLI: python add_two_nums.py 3 4
"""


Number = Union[int, float]

def parse_number(s: str) -> Number:
        s = s.strip()
        # Try integer first, then float
        try:
                return int(s)
        except ValueError:
                try:
                        return float(s)
                except ValueError:
                        raise ValueError(f"Invalid number: {s!r}")

def add(a: Number, b: Number) -> Number:
        return a + b

def main(argv):
        if len(argv) >= 3:
                a = parse_number(argv[1])
                b = parse_number(argv[2])
        else:
                try:
                        a = parse_number(input("Enter first number: "))
                        b = parse_number(input("Enter second number: "))
                except EOFError:
                        print("No input provided. Exiting.")
                        return 1
                except ValueError as e:
                        print(e)
                        return 1

        result = add(a, b)
        # print as int when both inputs were ints
        if isinstance(a, int) and isinstance(b, int):
                print(int(result))
        else:
                print(result)
        return 0

if __name__ == "__main__":
        sys.exit(main(sys.argv))


# write function to sort two arrays and find median of the combined array 
def find_median_sorted_arrays(nums1, nums2):
    merged = sorted(nums1 + nums2)
    n = len(merged)
    mid = n // 2
    if n % 2 == 0:
        return (merged[mid - 1] + merged[mid]) / 2
    else:
        return merged[mid]
    
# Example usage:
# nums1 = [1, 3]