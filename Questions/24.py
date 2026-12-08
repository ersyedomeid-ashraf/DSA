"""
Write a program to find the maximum consecutive ones in an array.
"""

nums = [1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1]

count = 0
max_count = 0

for i in range(0, len(nums)):

    if nums[i] == 1:
        count += 1

    else:
        max_count = max(max_count, count)
        count = 0

max_count = max(max_count, count)

print(max_count)


# Another one

nums = [2, 2, 2, 9, 9, 3, 2, 2, 2, 2, 9, 9, 2, 2, 2, 9]

count = 0
max_count = 0

for i in range(0, len(nums)):

    if nums[i] == 2:
        count += 1

    else:
        max_count = max(max_count, count)
        count = 0

max_count = max(max_count, count)

print(max_count)


"""
Write a program to find the maximum consecutive ones in an array.
"""


nums = [11, 22, 11, 11, 11, 11, 22, 22, 11, 11, 11, 11, 11, 22, 22, 22, 11, 11, 11]

count = 0
max_count = 0

for i in range(0, len(nums)):

    if nums[i] == 11:
        count += 1

    else:
        max_count = max(max_count, count)
        count = 0

max_count = max(max_count, count)

print(max_count)
