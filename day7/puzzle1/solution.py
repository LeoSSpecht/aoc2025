

def calculate_split_for_row(row, loc):
    if row[loc] == ".":
        row[loc] = "|"
    elif row[loc] == "^":
        row[loc-1] = "|"
        row[loc+1] = "|"
        return 1
    return 0
        

def calculate_splits(beans):
    current_status = beans[1]

    for i in range(len(beans[0])):
        if beans[0][i] == "S":
            current_status[i] = "|"
    splits = 0
    for row in range(2, len(beans)):
        row_data = beans[row]
        for bean_i in range(len(current_status)):
            if current_status[bean_i] == "|":
                splits += calculate_split_for_row(row_data, bean_i)
        current_status = row_data

    return splits
                

with open('day7/puzzle1/input.txt') as f:
    lines = f.readlines()
    beans = [
        [i for i in b] for b in lines
    ]
    splits = calculate_splits(beans)
    print(splits)
