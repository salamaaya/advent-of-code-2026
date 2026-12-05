file = open("input.txt", "r")

order = ['r', 'o', 'y', 'g', 'b', 'v']
total_distance = 0
prev_waypoint = 'r'

for line in file:
    program = line.strip()
    for waypoint in list(program):
        distance = order.index(waypoint) - order.index(prev_waypoint)
        if distance <= 0:
            distance += 6

        total_distance += distance
        prev_waypoint = waypoint
    print(total_distance)
    break

file.close()
