def calculate_area(c1, c2):
    return (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)

# L1 is the "edges" of the inner rectangle
# L2 is the edge of the polygon
def lines_intersect(l1_1, l1_2, l2_1, l2_2):
    l1_x_min = min(l1_1[0], l1_2[0])
    l1_x_max = max(l1_1[0], l1_2[0])

    l1_y_min = min(l1_1[1], l1_2[1])
    l1_y_max = max(l1_1[1], l1_2[1])

    l2_x_min = min(l2_1[0], l2_2[0])
    l2_x_max = max(l2_1[0], l2_2[0])

    l2_y_min = min(l2_1[1], l2_2[1])
    l2_y_max = max(l2_1[1], l2_2[1])
    
    # Checks the edge of the polygon is in or crosses the rectangle
    # Does this by checking the min and max bounds
    #       | Polygon edge
    #       |
    # ------------ ->Rectangle
    #       |    
    #       |
    #       |
    # ------------ -> Rectangle
    #       |
    #       |   
    # The max y of the edge is greater than the min y of the rectangle
    # The min y of the edge, is before the max y of the rectangle
    # This also allows for the boundaries being the same, as if the min y of
    # the edge is == the max y of the rectangle, they are just touching
    # and are considered valid
    # Heavily inspited by https://github.com/shorrockin/adventofcode2025/blob/master/lib/day09.ex
    return (l2_x_max > l1_x_min and 
        l2_x_min < l1_x_max and 
        l2_y_max > l1_y_min and 
        l2_y_min < l1_y_max)


def has_intersections(vertices, p1, p3):
    # My original approach was to check if any edges of the 
    # rectangle crossed the polygon, but this is much harder
    # The easier approach is to check if any edges of the polygon
    # intersect with the rectangle
    for i in range(len(vertices)):
        e1 = vertices[i]
        e2 = vertices[(i + 1) % len(vertices)]

        if lines_intersect(p1, p3, e1, e2):
            return True
        
    return False

def get_largest_area(coordinates, max_x):
    biggest = 0
    for i in range(len(coordinates)):
        for j in range(i + 1, len(coordinates)):
            area = calculate_area(coordinates[i], coordinates[j])
            if area > biggest and not has_intersections(coordinates, coordinates[i], coordinates[j]):
                biggest = area
    return biggest


with open('day9/puzzle2/input.txt') as f:
    lines = f.readlines()
    max_x = 0
    tiles = []
    for line in lines:
        coord = [int(z) for z in line.split(",")]
        max_x = max(coord[0], max_x)
        tiles.append(coord)
    area = get_largest_area(tiles,max_x)
    print(area)