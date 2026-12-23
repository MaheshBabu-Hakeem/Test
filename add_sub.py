import argparse

parser = argparse.ArgumentParser(description="Add and subtract two integers.")
parser.add_argument("num1", nargs="?", type=int, default=15, help="first number (default: 15)")
parser.add_argument("num2", nargs="?", type=int, default=7, help="second number (default: 7)")
args = parser.parse_args()

num1 = args.num1
num2 = args.num2

addition = num1 + num2
subtraction = num1 - num2

print("First number:", num1)
print("Second number:", num2)
print("Addition:", addition)
print("Subtraction:", subtraction)
