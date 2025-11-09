#!/usr/bin/env python3
"""Simple program to sum two numbers.

Usage:
  - Run with two arguments: python main.py 2 3
  - Or run without args and you'll be prompted for input.
"""

import sys


def sum_two_numbers(a, b):
	"""Return the sum of two numbers.

	Accepts numeric types (int/float). Returns a float when inputs are non-integer.
	"""
	return a + b


def main():
	args = sys.argv[1:]
	if len(args) >= 2:
		try:
			a = float(args[0])
			b = float(args[1])
		except ValueError:
			print("Error: please provide two numeric arguments.", file=sys.stderr)
			sys.exit(1)
	else:
		try:
			a = float(input("Enter first number: ").strip())
			b = float(input("Enter second number: ").strip())
		except ValueError:
			print("Error: invalid input; please enter numeric values.", file=sys.stderr)
			sys.exit(1)

	result = sum_two_numbers(a, b)
	# If both inputs are whole numbers, present result as int for nicer output
	if float(a).is_integer() and float(b).is_integer():
		# cast to int when result is whole
		if float(result).is_integer():
			print(int(result))
			return
	print(result)


if __name__ == "__main__":
	main()