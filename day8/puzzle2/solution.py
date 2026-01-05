import heapq

def calculate_distance(p1, p2):
    x = (p1[0] - p2[0]) ** 2
    y = (p1[1] - p2[1]) ** 2
    z = (p1[2] - p2[2]) ** 2

    return (x + y + z) ** (1/2)

def get_box_name(box):
    r = ""
    for i in box:
        r += str(i) + ","
    return r

def print_if_id(id, location):
    if id == '26759,77764,94612,':
        print(location)

def calculate_closest_boxes(boxes, n_shortest=10, top_n_circuits=3):
    shortest_distances = []

    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if i != j:
                distance = calculate_distance(boxes[i], boxes[j])
                heapq.heappush(shortest_distances, (distance, boxes[i], boxes[j]))
    
    circuits = {}
    circuit_ids = set()

    try:
        for i in range(len(shortest_distances)):
            distance, box1, box2 = heapq.heappop(shortest_distances)
            box1_id = get_box_name(box1)
            box2_id = get_box_name(box2)
            print_if_id(box1_id, "Got box 1 - " + box2_id)
            print_if_id(box2_id, "Got box 2 - " + box1_id)

            if box1_id in circuits and box2_id in circuits:
                print_if_id(box1_id, "Both IDs - Box 1")
                print_if_id(box2_id, "Both IDs - Box 2")
                # When separate circuits are joining
                if circuits[box1_id][0] != circuits[box2_id][0]:
                    print_if_id(box1_id, "Both IDs did not match - Box 1 - Old id" + circuits[box2_id][0])
                    print_if_id(box2_id, "Both IDs did not match - Box 2 - Old id" + circuits[box2_id][0])

                    old_id = circuits[box2_id][0]
                    new_id = circuits[box1_id][0]
                    new_distance = circuits[box1_id][1] + circuits[box2_id][1]

                    # Even if changing them, this does not point to the same list
                    # Box1 and Box2 might point to different lists and subsequent updates might not work
                    # What is the optimal way to do this?
                    new_list = [new_id, new_distance]

                    for circuit in circuits:
                        if circuits[circuit][0] == old_id or circuits[circuit][0] == new_id:
                            circuits[circuit] = new_list
                    print_if_id(old_id, "Removing old id " + box1_id + " - " + box2_id)
                    circuit_ids.remove(old_id)
                else:
                    pass
                    # print("Circuits already on the same system, nothing to do here!")
            elif box1_id in circuits:
                circuits[box1_id][1] += 1
                circuits[box2_id] = circuits[box1_id]
                print_if_id(box1_id, "Box id 1 matched")

            elif box2_id in circuits:
                circuits[box2_id][1] += 1
                circuits[box1_id] = circuits[box2_id]
                print_if_id(box2_id, "Box id 2 matched")

            else:
                print_if_id(box1_id, "None matched - Box 1")
                print_if_id(box2_id, "None matched - Box 2")

                circuit_count = [box1_id, 2]
                circuits[box1_id] = circuit_count
                circuits[box2_id] = circuit_count
                circuit_ids.add(box1_id)
            if circuits[box1_id][1] == len(boxes):
                print("Found single set", box1[0], box2[0],  box1[0]*box2[0])
                break
    except Exception as err:
        # print()
        # print(circuits)
        # print(circuit_ids)
        print("Error", err)

    biggest_circuits = []
    for circuit in circuit_ids:
        heapq.heappush(biggest_circuits, (-circuits[circuit][1], circuit))

    t = 1
    for i in range(top_n_circuits):
        t *= -heapq.heappop(biggest_circuits)[0]
    return t

with open('day8/puzzle2/input.txt') as f:
    lines = f.readlines()
    boxes = []
    for line in lines:
        boxes.append([int(i) for i in line.split(",")])
    splits = calculate_closest_boxes(
        boxes,
        1000
    )
    print(splits)