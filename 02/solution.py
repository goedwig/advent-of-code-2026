with open("./input.txt") as f:
    program = list(f.read())

waypoints = "roygbv"


def get_distance(p1, p2):
    if p1 < p2:
        return p2 - p1
    elif p1 > p2:
        return 6 - p1 + p2
    else:
        return 6


# part 1
total_distance = 0
current_position = 0
for move in program:
    new_position = waypoints.index(move)
    total_distance += get_distance(current_position, new_position)
    current_position = new_position

print(total_distance)

# part 2
total_distance = 0
current_position = 0
while True:
    if not program:
        break
    program.sort(key=lambda move: get_distance(current_position, waypoints.index(move)))
    move = program.pop()
    new_position = waypoints.index(move)
    total_distance += get_distance(current_position, new_position)
    current_position = new_position

print(total_distance)
