
def find_all_paths_inner(graph, curr, destination, path, memo):
    if curr in memo:
        return memo[curr]

    if curr == destination:
        return 1

    if curr in path:
        # Detected a cycle
        return 0

    path.add(curr)
    
    total = 0
    for d in graph.get(curr, []):
        found = find_all_paths_inner(graph, d, destination, path, memo)
        total += found

    memo[curr] = total

    path.remove(curr)
    return total 


def find_all_paths(graph, origin, destination):
    return find_all_paths_inner(graph, origin, destination, set(), {})

with open('day11/puzzle2/input.txt') as f:
    lines = f.readlines()

    graph = {}

    for line in lines:
        origin, destinations = line.split(": ")
        destinations = destinations.split()

        graph[origin] = destinations

    # Interesting way of doing it, but didn't come up with it on my own
    # I was originally trying to find the full path and doing some caching, but it ended up being too slow
    # The only issue with this approach is that if there is a cycle or a scenario where 
    # 🤡 after some thinking I figured the path svr->dac->fft->out does not exist, the term after the + is 0
    print(
		find_all_paths(graph,'svr', 'fft') * find_all_paths(graph,'fft', 'dac') * find_all_paths(graph,'dac', 'out')
		+ find_all_paths(graph,'svr', 'dac') * find_all_paths(graph,'dac', 'fft') * find_all_paths(graph,'fft', 'out')
	)

