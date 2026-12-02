# "roygbv" repeating
# program = "obbvb"

distances = {
        "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
        "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
        "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
        "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
        "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
        }

sorting = { "r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1 }

def part1(input):
    program = input
    current_spot = "r"
    distance = 0
    for waypoint in program:
        distance += distances[current_spot][waypoint]
        current_spot = waypoint
    return distance


def part2(input):
    program = input
    optimized_program = "".join(sorted(program, key=lambda c: sorting[c], reverse=True))
    current_spot = optimized_program[0]
    distance = 0
    for waypoint in optimized_program:
        distance += distances[current_spot][waypoint]
        current_spot = waypoint
    return distance


if __name__ == "__main__":
    with open("input.txt") as f:
        input = f.read().strip()
        print(f'Part 1: {part1(input)}')
        print(f'Part 2: {part2(input)}')

