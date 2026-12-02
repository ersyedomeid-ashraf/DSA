"""
Write a program to find the missing number in an array containing n distinct numbers from the range 0 to n.
Use a Frequency Map to identify the missing number.
"""

nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]

n = len(nums)
freq = {}

for i in range(0, n + 1):
    freq[i] = 0

for num in nums:
    freq[num] = 1

for k, v in freq.items():
    if v == 0:

        print(k)


# Another one
nums = [1, 4, 3, 6, 7, 9, 0, 8, 5]

n = len(nums)
freq = {}

for i in range(0, n + 1):
    freq[i] = 0

for num in nums:
    freq[num] = 1

for k, v in freq.items():
    if v == 0:

        print(k)


"""
Write a program to find the missing number in an array using the Optimal Approach.
"""

nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]

n = len(nums)

total = n * (n + 1) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)


# Another one


nums = [1, 2, 4, 5, 6, 7, 8, 9, 10]

n = len(nums)

total = (n + 1) * (n + 2) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)
