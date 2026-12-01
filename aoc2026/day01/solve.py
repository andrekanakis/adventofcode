from collections import defaultdict

def part1(f):
    occurances = defaultdict(int)
    for number in f:
        occurances[number.strip()] += 1
    sorted_occurances = sorted(occurances.items(), key=lambda x: x[1], reverse=False)
    first = int(sorted_occurances[0][0])
    second = int(sorted_occurances[1][0])
    third = int(sorted_occurances[2][0])
    print(f"{first}, {second}, {third}")
    print(f"{first * second * third}")

if __name__ == "__main__":
    with open("input.txt") as f:
        part1(f)
