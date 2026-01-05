

'''
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

Each item can only be included once, if it is included twice it is the same as not including it
If it is included 3 times, it is the same as including it once
'''

def update_state(current_state, change):
    current_state = current_state[::1]
    for c in change:
        current_state[c] = (current_state[c] + 1) % 2
    return current_state
    

def find_state_recursive(current_state, expected_state, buttons, buttons_i, min_changes, changes = 0):
    if changes >= min_changes:
        return min_changes

    if current_state == expected_state:
        return changes
    
    if buttons_i >= len(buttons):
        return len(buttons)

    new_state = update_state(current_state, buttons[buttons_i])
    including = find_state_recursive(new_state, expected_state, buttons, buttons_i + 1, min_changes, changes + 1)
    not_including = find_state_recursive(current_state, expected_state, buttons, buttons_i + 1, min(min_changes, including),changes)

    return min(including, not_including)


def get_min_changes_for_machine(machine, buttons, joltages):
    return find_state_recursive([0 for i in machine], machine, buttons, 0, len(buttons), 0)

with open('day10/puzzle1/input.txt') as f:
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