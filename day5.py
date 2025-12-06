input = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""

with open("inputs/day5.txt") as f:
    input = f.read()

def parse_input(input):
  sections = input.strip().split("\n\n")
  ranges = []
  for line in sections[0].splitlines():
      start, end = map(int, line.split("-"))
      ranges.append((start, end))
  numbers = list(map(int, sections[1].splitlines()))
  return ranges, numbers

def is_in_ranges(number, ranges):
  for start, end in ranges:
      if start <= number <= end:
          return True
  return False

def count_numbers_in_ranges(ranges, numbers):
  count = 0
  for number in numbers:
      if is_in_ranges(number, ranges):
          count += 1
  return count

ranges, numbers = parse_input(input)
result = count_numbers_in_ranges(ranges, numbers)
print(f"Part 1: {result}")

def non_overlapping_ranges(ranges):
    # sort ranges by start
    ranges = sorted(ranges, key=lambda x: x[0])
    merged_ranges = []
    updated = False
    current_start, current_end = ranges[0]
    for start, end in ranges[1:]:
        if start <= current_end + 1:  # overlapping or contiguous
            current_end = max(current_end, end)
            updated = True
        else:
            merged_ranges.append((current_start, current_end))
            current_start, current_end = start, end
    merged_ranges.append((current_start, current_end))
    return merged_ranges, updated


def count_fresh_ingredients(ranges):
    cnt = 0
    for start, end in ranges:
        cnt += end - start + 1
    return cnt

updated = True
corrected_ranges = ranges
i = 0
while updated:
    _ranges, updated  = non_overlapping_ranges(corrected_ranges)
    # print(f"corrected rangelist. has_updates={updated}")
    corrected_ranges = _ranges
    i += 1

# print(f"Final corrected ranges after {i} iterations ({len(corrected_ranges)} ranges):")

print(f"Part 2: {count_fresh_ingredients(corrected_ranges)}")

