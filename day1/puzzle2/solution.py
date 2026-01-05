
'''
Returns tuple (-1 | 1, int)
1 means right
-1 means left
'''
def get_instruction(instruction):
    return 1 if instruction[0] == "R" else -1, int(instruction[1:])

def calculate_password(instructions,*, starting_point = 50, match = 0, dial_size = 99):
    password = 0
    for instruction in instructions:
        direction, magnitute = get_instruction(instruction)
        rotations = abs((starting_point + direction * magnitute) // (dial_size + 1))
        starting_point = (starting_point + direction * magnitute) % (dial_size + 1)
        password += rotations
    return password


with open('day1/puzzle1/input.txt') as f:
    lines = f.readlines()
    print(calculate_password(lines))
