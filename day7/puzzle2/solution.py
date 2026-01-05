

def calculate_split_for_row(row, loc, old_bean_count):
    
    if row[loc] == -1:
        row[loc-1] += old_bean_count
        row[loc+1] += old_bean_count
    else:
        row[loc] += old_bean_count
    return 0
        

def calculate_splits(beans):
    current_status = beans[1]

    for i in range(len(beans[0])):
        if beans[0][i] == 1:
            current_status[i] = 1
    for row in range(2, len(beans)):
        row_data = beans[row]
        for bean_i in range(len(current_status)):
            if current_status[bean_i] > 0:
                calculate_split_for_row(row_data, bean_i, current_status[bean_i])
        current_status = row_data

    return sum(current_status)
                

with open('day7/puzzle2/input.txt') as f:
    lines = f.readlines()
    beans = [
        # 0   -> .
        # -1  -> ^
        # > 0 -> | 
        [0 if i == "." else (-1 if i == "^" else 1) for i in b.strip()] for b in lines
    ]
    splits = calculate_splits(beans)
    print(splits)
