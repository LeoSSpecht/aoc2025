
def find_all_paths_inner(graph, curr, destination, path):
    if curr == destination:
        return 1

    if curr in path:
        # Detected a cycle
        return 0

    path.append(curr)
    destinations = graph[curr]

    total = 0
    for d in destinations:
        found = find_all_paths_inner(graph, d, destination, path)
        total += found

    path.pop()
    return total 


def find_all_paths(graph, origin, destination):
    return find_all_paths_inner(graph, origin, destination, [])

with open('day11/puzzle1/input.txt') as f:
    lines = f.readlines()

    graph = {}

    for line in lines:
        origin, destinations = line.split(": ")
        destinations = destinations.split()

        graph[origin] = destinations

    all_paths = find_all_paths(graph, "svr", "out")
    print(all_paths)

