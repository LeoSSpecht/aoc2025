
def is_invalid_id(id):
    id_string = str(id)
    id_size = len(id_string)
    if id_size % 2 != 0:
        return False
    

    return id_string[0:id_size//2] == id_string[id_size//2:]

def calculate_invalid_ids(id_ranges):
    # It can only be numbers that have even number of digits
    # One way is to go through all ids, and evaluate them
    result = []
    for r in id_ranges:
        left, right = r.split("-")
        left, right = int(left), int(right)
        while left <= right:
            if is_invalid_id(left):
                result.append(left)
            left += 1

    return result

with open('day2/puzzle1/input.txt') as f:
    lines = f.readlines()
    line = lines[0].split(",")
    invalid_ids = calculate_invalid_ids(line)
    print(sum(invalid_ids))