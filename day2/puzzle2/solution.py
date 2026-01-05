def is_invalid_pattern(id, pattern):
    id_size = len(id)
    pattern_size = len(pattern)
    if id_size % pattern_size != 0:
        return False
    
    for i in range(pattern_size, id_size, pattern_size):
        if id[i:i +pattern_size] != pattern:
            return False

    return True



def is_invalid_id(id):
    id_string = str(id)
    for i in range(1,len(id_string)//2+1):
        if is_invalid_pattern(id_string, id_string[0:i]):
            return True
    return False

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

with open('day2/puzzle2/input.txt') as f:
    lines = f.readlines()
    line = lines[0].split(",")
    invalid_ids = calculate_invalid_ids(line)
    print(sum(invalid_ids))