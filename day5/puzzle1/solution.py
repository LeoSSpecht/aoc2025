


def calculate_fresh_ingredients(ranges, ingredients):
    fresh_ingredients_ranges = []
    for ran in ranges:
        l,r = ran.split("-")
        l,r = int(l),int(r)
        fresh_ingredients_ranges.append([l,r])
    

    fresh_ingredients_ranges.sort()

    print("Finished shorting")
    count = 0
    for ingredient in ingredients:
        for r in fresh_ingredients_ranges:
            if r[0] <= int(ingredient) <= r[1]:
                count += 1
                break
    return count

with open('day5/puzzle1/input.txt') as f:
    lines = f.readlines()
    ranges = []
    ingredients = []

    broke = False
    for line in lines:
        if not line.strip():
            broke = True
            continue
        if broke:
            ingredients.append(line.strip())
        else:
            ranges.append(line.strip())
    


    power = calculate_fresh_ingredients(ranges, ingredients)
    print(power)
