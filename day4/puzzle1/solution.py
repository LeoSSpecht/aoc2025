import copy

def get_value_at_position(rolls, row, col):
    if row >= len(rolls) or row < 0:
        return 0
    if col >= len(rolls[0]) or col < 0:
        return 0
    return 1 if rolls[row][col] == "@" else 0

def calculate_total_rolls(rolls, max_rows_in_region = 4):
    positions = [
        (-1,-1),
        (-1,0),
        (-1,+1),
        (0,-1),
        (0,+1),
        (+1,-1),
        (+1,0),
        (+1,+1)
    ]

    valid_rolls = 0
    for row in range(len(rolls)):
        for col in range(len(rolls[0])):
            rolls_in_range = 0
            for p in positions:
                rolls_in_range += get_value_at_position(rolls, row + p[0], col + p[1])
            if rolls_in_range < max_rows_in_region and rolls[row][col] == "@":
                valid_rolls += 1

    return valid_rolls
            




with open('day4/puzzle1/input.txt') as f:
    lines = f.readlines()
    rolls = [
         [i for i in line.strip()] for line in lines
    ]
    power = calculate_total_rolls(rolls)
    print(power)
