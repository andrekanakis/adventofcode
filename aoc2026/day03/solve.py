import math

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
            if input[row][col] != "#":
                continue

            for row2 in range(row, rows):
                for col2 in range(cols):
                    if (row2 == row and col2 <= col) or input[row2][col2] != "#":
                        continue

                    drow = row2 - row
                    dcol = col2 - col
                    if (drow + dcol) % 2 != 0:
                        continue

                    row3 = (row + row2 + dcol) // 2
                    col3 = (col + col2 - drow) // 2
                    row4 = (row + row2 - dcol) // 2
                    col4 = (col + col2 + drow) // 2
                    if (0 <= row3 < rows and 0 <= col3 < cols
                            and 0 <= row4 < rows and 0 <= col4 < cols
                            and input[row3][col3] == "#" and input[row4][col4] == "#"):
                        if (row, col) < (row3, col3) and (row, col) < (row4, col4):
                            res += 1

    return res



if __name__ == "__main__":
    input = []
    with open("input.txt") as f:
        for line in f:
            input.append(line.strip())

        print(f'Part 1: {part1(input)}')
        print(f'Part 2: {part2(input)}')
