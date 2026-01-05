


def calculate_power_for_pack(pack, size = 12):

    elements = []
    for i in range(size):
        elements.append(int(pack[-i -1]))
    elements.reverse()

    for i in range(len(pack) - size -1, -1, -1):
        battery = int(pack[i])
        for i in range(len(elements)):
            if battery >= elements[i]:
                old = elements[i]
                elements[i] = battery
                battery = old
            else:
                break

    s = 0
    for i in range(size):
        s += 10**i * elements[-i - 1]
    return s


def calculate_total_power(battery_packs):
    s = 0
    for pack in battery_packs:
        power_on_pack = calculate_power_for_pack(pack.strip())
        s += power_on_pack
    return s


with open('day3/puzzle1/input.txt') as f:
    lines = f.readlines()
    power = calculate_total_power(lines)
    print(power)
