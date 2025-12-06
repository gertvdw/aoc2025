with open("inputs/day3.txt") as f:
    lines = f.read().splitlines()


def find_highest_joltage(line: str) -> int:
    joltage = 0
    value_and_index_1 = (0,0)
    value_and_index_2 = (0,0)
    # find the highest number in line
    # that is not at the end of the line
    for char in line[:-1]:
        if int(char) > value_and_index_1[0]:
            value_and_index_1 = (int(char), line.index(char) + 1)
    
    # now find the highest number after the index of the first highest number
    for char in line[value_and_index_1[1]:]:
        if int(char) > value_and_index_2[0]:
            value_and_index_2 = (int(char), line.index(char) + 1)
    final_joltage = f"{value_and_index_1[0]}{value_and_index_2[0]}"
    print(f"Line: {line} => Highest joltage: {final_joltage}")
    return int(final_joltage)

total = sum(find_highest_joltage(line) for line in lines)
print(f"Total joltage: {total}")

def find_highest_joltage_in_12_chars(line: str) -> int:
    digits = [char for char in line]
    print(f"Digits: {digits}")
    
    # dynamic programming: dp[i][j] = max number using first i digits, selecting j digits
    n = len(digits)
    dp = [[""] * 13 for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
      for j in range(1, 13):
        # Option 1: skip current digit
        option1 = dp[i + 1][j]
        # Option 2: take current digit
        option2 = digits[i] + dp[i + 1][j - 1] if dp[i + 1][j - 1] != "" or j == 1 else ""
        # Choose the larger value
        print(f"option1: {option1:14}, option2: {option2:14} at i: {i}, j: {j}")
        if option2 and (option2 > option1):
          dp[i][j] = option2
        else:
          dp[i][j] = option1
    final_joltage = int(dp[0][12])
    print(f"Line: {line} => Highest 12-digit joltage: {final_joltage}")
    return final_joltage

total_12 = sum(find_highest_joltage_in_12_chars(line) for line in lines)
print(f"Total 12-digit joltage: {total_12}")