
def calculate_area(c1, c2):
    return (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)

def get_largest_area(coordinates):
    biggest = 0
    for i in range(len(coordinates)):
        for j in range(i + 1, len(coordinates)):
            area = calculate_area(coordinates[i], coordinates[j])
            biggest = max(biggest, area)
    return biggest



with open('day9/puzzle1/input.txt') as f:
    lines = f.readlines()
    tiles = [
        [int(z) for z in i.split(",")] for i in lines
    ]
    area = get_largest_area(tiles)
    print(area)