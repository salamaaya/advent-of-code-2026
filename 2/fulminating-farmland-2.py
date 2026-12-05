file = open("input.txt", "r")

order = ['r', 'o', 'y', 'g', 'b', 'v']
total_distance = 0
prev_waypoint = 'r'

distances = {}
for src in order:
    for dst in order:
        distance = order.index(dst) - order.index(src)
        if distance <= 0:
            distance += 6

        distances[src + dst] = distance

for line in file:
    program = list(line.strip())

    instructions = {}
    for waypoint in program:
        if waypoint in instructions:
            instructions[waypoint] += 1
        else:
            instructions[waypoint] = 1

    while instructions:
        max_distance = 0
        max_waypoint = prev_waypoint
        for waypoint in list(instructions.keys()):
            if instructions[waypoint] > 0:
                distance = distances[prev_waypoint + waypoint]
                if distance > max_distance:
                    max_distance = distance
                    max_waypoint = waypoint
            else:
                del instructions[waypoint]

        total_distance += max_distance
        prev_waypoint = max_waypoint
        if prev_waypoint in instructions:
            instructions[prev_waypoint] -= 1

    print(total_distance)
    break

file.close()
