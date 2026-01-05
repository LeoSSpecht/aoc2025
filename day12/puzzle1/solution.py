def presents_fit_in_shape(presents, areas, tree):
    total_available_area = tree["width"] * tree["height"]
    total_area = 0
    for i in range(len(tree["shapes"])):
        total_area += areas[i] * tree["shapes"][i]

    if total_area > total_available_area:
        return 0

    return 1

with open('day12/puzzle1/input.txt') as f:
    lines = f.readlines()

    shapes = []
    areas = []

    n_of_shapes = 6
    size_of_shape = 3

    for i in range(n_of_shapes):
        start = i *(size_of_shape + 2) + 1
        end = start + size_of_shape
        shape_lines = lines[start:end]

        shape = []
        area = 0
        for line in shape_lines:
            line = line.strip()
            shape_row = [1 if i == "#" else 0 for i in line]
            shape.append(shape_row)
            area += sum(shape_row)
        areas.append(area)
        shapes.append(shape)

    start_trees = (n_of_shapes) * (size_of_shape + 2)

    trees_data = lines[start_trees:]
    total = 0

    for line in trees_data:
        line = line.strip()
        size, shapes_to_include = line.split(": ")
        width, height = size.split("x")
        tree = {
            "width": int(width),
            "height": int(height),
            "shapes": [int(i) for i in shapes_to_include.split()]
        }
        total += presents_fit_in_shape(shapes, areas, tree)
    print(total)

    
