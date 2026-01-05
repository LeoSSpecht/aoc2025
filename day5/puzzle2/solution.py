def calculate_fresh_ingredients(ranges):
    fresh_ingredients_ranges = []
    for ran in ranges:
        l,r = ran.split("-")
        l,r = int(l),int(r)
        fresh_ingredients_ranges.append([l,r])
    
    fresh_ingredients_ranges.sort()

    final_ranges = []

    for l,r in fresh_ingredients_ranges:
        if not final_ranges:
            final_ranges.append([l,r])
            continue

        if l <= final_ranges[-1][1]:
            final_ranges[-1][1] = max(r,final_ranges[-1][1])
        else:
            final_ranges.append([l,r])
        
    s = 0
    for l,r in final_ranges:
        s += r-l+1
    return s


with open('day5/puzzle2/input.txt') as f:
    lines = f.readlines()
    ranges = []

    for line in lines:
        ranges.append(line.strip())
    
    power = calculate_fresh_ingredients(ranges)
    print(power)
