"""
Write a program to find the maximum subarray sum using Brute Force.
"""

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

n = len(nums)
maximum = float("-inf")

for i in range(0, n):
    total = 0

    for j in range(i, n):
        total = total + nums[j]

        if total > maximum:
            maximum = total

print(maximum)


"""
Write a program to find the maximum subarray sum using Brute Force.
"""

nums = [3, -2, 5, -1, 6, -3, 2]

n = len(nums)
maximum = float("-inf")

for i in range(0, n):
    total = 0

    for j in range(i, n):
        total = total + nums[j]

        if total > maximum:
            maximum = total

print(maximum)


"""
Write a program to find the maximum subarray sum using Brute Force.
"""

nums = [1, 2, 3, 4, 5, -10, 6]

n = len(nums)
maximum = float("-inf")

for i in range(0, n):
    total = 0

    for j in range(i, n):
        total = total + nums[j]

        if total > maximum:
            maximum = total

print(maximum)


"""
Write a program to find the maximum subarray sum using Optimal Approach.
"""

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

n = len(nums)
maximum = float("-inf")
total = 0

for i in range(0, n):
    total = total + nums[i]

    if total > maximum:
        maximum = total

    if total < 0:
        total = 0

print(maximum)


"""
Write a program to find the maximum subarray sum using Optimal Approach.
"""

nums = [2, 3, -8, 5, 6, -2, 4, -1]

n = len(nums)
maximum = float("-inf")
total = 0

for i in range(0, n):
    total = total + nums[i]

    if total > maximum:
        maximum = total

    if total < 0:
        total = 0

print(maximum)


"""
Write a program to find the maximum subarray sum using Optimal Approach.
"""

nums = [-9, -4, -6, -2, -8, -3]

n = len(nums)
maximum = float("-inf")
total = 0

for i in range(0, n):
    total = total + nums[i]

    if total > maximum:
        maximum = total

    if total < 0:
        total = 0

print(maximum)
