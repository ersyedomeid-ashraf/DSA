"""
Write a program to solve the Two Sum problem using Brute Force.
"""

# Brute Approach solution

nums = [5, 9, 1, 2, 4, 15, 6, 3]

n = 8
target = 13

for i in range(0, n - 1):

    for j in range(i + 1, n):

        if nums[i] + nums[j] == target:
            print([i, j])


"""
Write a program to solve the Two Sum problem using Brute Force.
"""

# Brute Approach solution

nums = [12, 7, 5, 3, 8, 10, 4, 6]

n = 8
target = 15

for i in range(0, n - 1):
    for j in range(i + 1, n):
        if nums[i] + nums[j] == target:
            print([i, j])


"""
Write a program to solve the Two Sum problem using Brute Force.
"""

# Brute Approach Solution

nums = [8, 3, 12, 7, 5, 14, 6, 9]

n = 8
target = 17

for i in range(0, n - 1):

    for j in range(i + 1, n):

        if nums[i] + nums[j] == target:
            print([i, j])


"""
Write a program to solve the Two Sum problem using Optimal Approach.
"""

# Optimal Solution

nums = [5, 9, 1, 2, 4, 15, 6, 3]

target = 13
n = len(nums)
hash_map = {}

for i in range(0, n):

    remaining = target - nums[i]

    if remaining in hash_map:
        print([hash_map[remaining], i])

    hash_map[nums[i]] = i


"""
Write a program to solve the Two Sum problem using Optimal Approach.
"""

# Optimal Solution

nums = [18, 7, 13, 4, 21, 9, 6, 15]

target = 25
n = len(nums)
hash_map = {}

for i in range(0, n):

    remaining = target - nums[i]

    if remaining in hash_map:
        print([hash_map[remaining], i])

    hash_map[nums[i]] = i
