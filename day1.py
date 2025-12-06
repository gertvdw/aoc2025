
input = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""
# input = """L50"""

with open('inputs/day1.txt') as f:
    input = f.read()

dial = 50
zeroes = 0
clickzeroes = 0
test = 0

for line in input.splitlines():
    direction = line[0]
    steps = int(line[1:])

    mod = -1  if direction == 'L' else 1

    # brute force yaay
    while steps > 0:
        steps -= 1

        if direction == 'L':
            dial = (dial - 1) % 100
        else:
            dial = (dial + 1) % 100
        if dial == 0:
            clickzeroes += 1



    if dial == 0:
        zeroes += 1

print(f"Reached zero {zeroes} times")
print(f"Zeroes at rotation = {clickzeroes}")
