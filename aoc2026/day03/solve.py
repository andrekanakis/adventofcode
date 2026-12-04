def part1(input):
    rows = len(input)
    cols = len(input[0])
    res = 0

    for row in range(rows):
        for col in range(cols):
            if input[row][col] != "#":
                continue

            for row2 in range(row + 1, rows):
                col2 = col + (row2 - row)
                if col2 >= cols:
                    break
                if (input[row2][col2] == "#"
                        and input[row2][col] == "#" and input[row][col2] == "#"):
                    res += 1
    return res


def part2(input):
    rows = len(input)
    cols = len(input[0])
    res = 0

    for row in range(rows):
        for col in range(cols):
            for row2 in range(row + 1, rows):
                size = row2 - row
                col2 = col + size
                if col2 >= cols:
                    break
                for offset in range(size):
                    if (input[row][col + offset] == "#"
                            and input[row + offset][col2] == "#"
                            and input[row2][col2 - offset] == "#"
                            and input[row2 - offset][col] == "#"):
                        res += 1
    return res



if __name__ == "__main__":
    input = []
    with open("input.txt") as f:
        for line in f:
            input.append(line.strip())

        print(f'Part 1: {part1(input)}')
        print(f'Part 2: {part2(input)}')
