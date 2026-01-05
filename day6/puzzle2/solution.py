

def perform_op(current, n, op):
    if op == "*":
        return current * n
    elif op == "+":
        return current + n
    return 0

def solve_for_column(numbers_in_column, op):
    r = 1 if op == "*" else 0
    digits_per_number = len(numbers_in_column[0])
    for col in range(digits_per_number):
        n = 0
        for row in range(len(numbers_in_column)):
            digit = numbers_in_column[row][col]
            if digit.isnumeric():
                n *= 10 
                n += int(digit)
        
        r = perform_op(r, n, op)
    return r

def calculate_math_homework(numbers, ops):
    total = 0
    for i in range(len(numbers)):
        total += solve_for_column(numbers[i], ops[i])
    return total

with open('day6/puzzle2/input.txt') as f:
    lines = f.readlines()
    ranges = []

    ops = lines.pop().split()
    numbers = []

    curr_numbers = ['' for i in range(len(lines))]
    for col in range(len(lines[0])):
        all_spaces = True
        for rows_2 in range(len(lines)):
            current_digit = lines[rows_2][col]
            curr_numbers[rows_2] += lines[rows_2][col]
            if current_digit != " " and current_digit != "\n":
                all_spaces = False
        if all_spaces:
            numbers.append([i[:-1] for i in curr_numbers])
            curr_numbers = ['' for i in range(len(lines))]
            
    power = calculate_math_homework(numbers, ops)
    print(power)
