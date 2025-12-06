"""
You get inside and take the elevator to its only other stop: the gift shop. "Thank you for visiting the North Pole!" gleefully exclaims a nearby sign. You aren't sure who is even allowed to visit the North Pole, but you know you can access the lobby through here, and from there you can access the rest of the North Pole base.

As you make your way through the surprisingly extensive selection, one of the clerks recognizes you and asks for your help.

As it turns out, one of the younger Elves was playing on a gift shop computer and managed to add a whole bunch of invalid product IDs to their gift shop database! Surely, it would be no trouble for you to identify the invalid product IDs for them, right?

They've even checked most of the product ID ranges already; they only have a few product ID ranges (your puzzle input) that you'll need to check. For example:

11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124

(The ID ranges are wrapped here for legibility; in your input, they appear on a single long line.)

The ranges are separated by commas (,); each range gives its first ID and last ID separated by a dash (-).

Since the young Elf was just doing silly patterns, you can find the invalid IDs by looking for any ID which is made only of some sequence of digits repeated twice. So, 55 (5 twice), 6464 (64 twice), and 123123 (123 twice) would all be invalid IDs.

None of the numbers have leading zeroes; 0101 isn't an ID at all. (101 is a valid ID that you would ignore.)

Your job is to find all of the invalid IDs that appear in the given ranges. In the above example:

    11-22 has two invalid IDs, 11 and 22.
    95-115 has one invalid ID, 99.
    998-1012 has one invalid ID, 1010.
    1188511880-1188511890 has one invalid ID, 1188511885.
    222220-222224 has one invalid ID, 222222.
    1698522-1698528 contains no invalid IDs.
    446443-446449 has one invalid ID, 446446.
    38593856-38593862 has one invalid ID, 38593859.
    The rest of the ranges contain no invalid IDs.

Adding up all the invalid IDs in this example produces 1227775554.

What do you get if you add up all of the invalid IDs?

"""
from __future__ import annotations

import re
from itertools import filterfalse

test_input = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

with open("inputs/day2.txt") as infile:
    test_input = infile.read()

def find_invalid_ids(range_str: str) -> list[int]:
    def is_invalid_id(id: str):
        if m := re.match(r"^([0-9]+)\1$", id):
            if not m.group(1).startswith("0"):
                return m.group(0)
        return None

    range_def = range_str.split("-")
    id_range = range(int(range_def[0]), int(range_def[1]) + 1)
    checked = map(is_invalid_id, [str(id) for id in id_range])
    only_invalids = filterfalse(lambda x: not x, checked)

    return [int(checked_id) for checked_id in only_invalids]

def find_invalid_ids_p2(range_str: str) -> list[int]:
    def is_invalid_id(id: str):
        if m := re.match(r"^([0-9]+)\1+$", id):
            if not m.group(1).startswith("0"):
                return m.group(0)
        return None

    range_def = range_str.split("-")
    id_range = range(int(range_def[0]), int(range_def[1]) + 1)
    checked = map(is_invalid_id, [str(id) for id in id_range])
    only_invalids = filterfalse(lambda x: not x, checked)

    return [int(checked_id) for checked_id in only_invalids]

invalid_accumulator = 0
extreme_invalid_accumulator = 0

for pair in test_input.split(","):
    invalids = find_invalid_ids(pair)
    extreme_invalids = find_invalid_ids_p2(pair)
    if len(invalids) > 0:
        invalid_accumulator = sum(invalids, invalid_accumulator)
    if len(extreme_invalids) > 0:
        extreme_invalid_accumulator = sum(extreme_invalids, extreme_invalid_accumulator)

print(f"Sum of all invalids: {invalid_accumulator}")
print(f"Sum of all extreme invalids: {extreme_invalid_accumulator}")