

def perform_op(current, n, op):
    if op == "*":
        return current * n
    elif op == "+":
        return current + n
    return 0

def calculate_math_homework(problems):
    numbers = len(problems) -1
    total = 0
    for i in range(len(problems[0])):
        op = problems[-1][i]
        r = 1 if op == "*" else 0
        for n in range(numbers):
            r = perform_op(r, int(problems[n][i]), op)
        total += r
    return total

with open('day6/puzzle1/input.txt') as f:
    lines = f.readlines()
    ranges = []

    for line in lines:
        ranges.append(line.strip().split())
    
    power = calculate_math_homework(ranges)
    print(power)
