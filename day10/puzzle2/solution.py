'''
Found this solution with BFS works, however, it is not efficient enough
for the problem space.
After some research it seems the solutions are using Linear Programmin solvers or
Gaussian systems to create bounds for the variables, and the solve for all of them
Maybe I will attempt those later.

- Attempted with Z3, had never used it before, but very interesting
- Maybe will attempt to create my own gaussian solver
'''

from collections import deque
from z3 import Optimize, Int, Sum, sat

MAX = 1_000_000_000
def update_state(current_state, change):
    current_state = current_state[::1]
    for c in change:
        current_state[c] += 1
    return current_state
    

def is_valid(current_state, expected_state):
    """Check if current state hasn't overshot the target"""
    for current, expected in zip(current_state, expected_state):
        if current > expected:
            return False
    return True

def find_state_bfs(initial_state, expected_state, buttons):
    queue = deque([(initial_state, 0)])
    visited = {tuple(initial_state)}
    
    while queue:
        current_state, changes = queue.popleft()
        
        if current_state == expected_state:
            return changes
        
        for button in buttons:
            new_state = update_state(current_state, button)
            state_tuple = tuple(new_state)
            
            if state_tuple not in visited and is_valid(new_state, expected_state):
                visited.add(state_tuple)
                queue.append((new_state, changes + 1))
    # Should never reach here
    return MAX


def get_min_changes_with_solver(initial_state, final_state, buttons):
    # Buttons is a list of tuples, each tuple indicated what indexes in the states
    # will be incremented by +1 once that button is clicked
    opt = Optimize()

    button_presses = [Int(f'button_{i}') for i in range(len(buttons))]
    for bp in button_presses:
        opt.add(bp >= 0)
    
    for i in range(len(initial_state)):
        target = final_state[i] - initial_state[i]
        
        # Build the sum: for each button, if it affects position i, add its press count
        contribution = 0
        for j, button in enumerate(buttons):
            if i in button:
                contribution += button_presses[j]
        
        # Add constraint: total contribution to position i must equal the target
        opt.add(contribution == target)

    total_presses = Sum(button_presses)
    opt.minimize(total_presses)

    if opt.check() == sat:
        # Get the model (the actual values Z3 found)
        model = opt.model()
        # Sum up all button presses from the solution
        result = sum(model[bp].as_long() for bp in button_presses)
        return result
    else:
        # No solution exists
        return MAX

def get_min_changes_for_machine(machine, buttons, joltage):
    initial_state = [0 for i in joltage]
    final_state = joltage
    # buttons
    return get_min_changes_with_solver(initial_state, final_state, buttons)
    # return find_state_bfs(, joltage, buttons)

with open('day10/puzzle2/input.txt') as f:
    lines = f.readlines()
    machines = []
    buttons = []
    joltages = []

    joltage_index = 0

    for line in lines:
        line = line.strip()

        machine_index = line.find("]")
        machines.append([0 if i == '.' else 1 for i in list(line[1:machine_index])])

        joltage_index = line.find("{")
        joltages.append([int(i) for i in line[joltage_index+1:-1].split(",")])

        buttons_string = line[machine_index + 2: joltage_index -1]
        buttons_unparsed = buttons_string.split()
        buttons_parsed = []
        for button in buttons_unparsed:
            buttons_parsed.append(
                [int(i) for i in button[1:-1].split(",")]
            )
        buttons.append(buttons_parsed)
        

    t = 0
    for machine, button, joltage in zip(machines, buttons, joltages):
        changes = get_min_changes_for_machine(machine, button, joltage)
        t += changes
    print(t)