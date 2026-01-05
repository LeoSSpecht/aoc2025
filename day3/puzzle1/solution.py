def calculate_power_for_pack(pack):
    # Left digit
    i1 = int(pack[-2])
    # Right digit
    i2 = int(pack[-1])

    for i in range(len(pack) -3, -1, -1):
        battery = int(pack[i])
        if battery >= i1:
            if i1 > i2:
                i2 = i1
            i1 = battery
    return i1 * 10 + i2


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