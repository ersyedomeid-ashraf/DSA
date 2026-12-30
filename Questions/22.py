# Revision

"""
Write a program to sort a list of names in alphabetical order using Selection Sort.
"""


def selection_sort(names):
    n = len(names)

    for i in range(0, n):
        mini_index = i

        for j in range(i + 1, n):
            if names[j] < names[mini_index]:
                mini_index = j

        names[i], names[mini_index] = names[mini_index], names[i]


names = ["Shahid", "Rahul", "Zayn", "Arpit", "Narendra", "Amit", "Kaif"]

selection_sort(names)

print(names)


"""
Write a program to sort a list of numbers in ascending order using Bubble Sort
"""

nums = [40, 12, 64, 56, 78, 98, 76, 45, 32, 234, 10, 30, 20, 5]

n = len(nums)

for i in range(n - 2, -1, -1):
    for j in range(0, i + 1):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print(nums)


"""
Write a program to check whether an array is sorted in ascending order or not.
"""

nums = [32, 34, 45, 4, 67, 77, 87, 89, 90, 92, 11, 23]


def isSorted(nums):

    n = len(nums)

    for i in range(0, n - 1):
        if nums[i] > nums[i + 1]:
            return False

    return True


print(isSorted(nums))

# OR

nums = [12, 23, 34, 45, 56, 67, 78, 89, 90]


def isSorted(nums):

    n = len(nums)

    for i in range(0, n - 1):
        if nums[i] > nums[i + 1]:
            return False

    return True


print(isSorted(nums))


"""
Write a program to right rotate an array by k positions.
"""

# Brute Force Approach

nums = [32, 34, 45, 4, 67, 77, 87, 89, 90, 92, 11, 23]

k = 3

n = len(nums)

rotations = k % n

for _ in range(0, rotations):
    # (_) is used because we don't need the loop variable, only repeat the loop
    e = nums.pop()
    nums.insert(0, e)

print(nums)


# Better Solution (Using Slicing)

nums = [98, 79, 57, 76, 24, 35, 51, 22, 10]

n = len(nums)

k = 5
k = k % n

nums[:] = nums[n - k :] + nums[: n - k]

print(nums)


# Optimal Approach (Using Reversal Algorithm)

nums = [44, 33, 56, 77, 88, 90, 22, 32, 12, 11]

n = len(nums)

k = 5
k = k % n


def reverse(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


reverse(nums, n - k, n - 1)
reverse(nums, 0, n - k - 1)
reverse(nums, 0, n - 1)

print(nums)


"""
Write a program to right rotate an array by one position.
"""

# Using Temporary Variable

nums = [22, 3, 44, 11, 55, -44, -6, 56, 87, -21, 72]

n = len(nums)

temp = nums[n - 1]

for i in range(n - 2, -1, -1):
    nums[i + 1] = nums[i]

nums[0] = temp

print(nums)


"""
Write a program to right rotate an array by one position.
"""

# Using Slicing

nums = [2, 3, 1, 4, 6, 8, 9, 6, 10, -2]

n = len(nums)

nums[:] = [nums[-1]] + nums[0 : n - 1]

print(nums)


"""
Write a program to search for a target element in an array using Linear Search.
"""

nums = [46, 68, -76, 53, 90, 87, -20, 65, 51, 34, 66, 88, 55]

target = 65


n = len(nums)


def linear_search(nums, target):
    for i in range(0, n):

        if nums[i] == target:
            return i

    return -1


print(linear_search(nums, target))


"""
Write a program to merge two sorted arrays into a single sorted array without duplicates
"""

nums1 = [1, 2, 3, 5, 6, 7, 8, 9, 10]
nums2 = [2, 3, 4, 5, 6, 11, 12, 13]

n = len(nums1)
m = len(nums2)

result = []

i = 0
j = 0

while i < n and j < m:

    if nums1[i] <= nums2[j]:

        if len(result) == 0 or result[-1] != nums1[i]:
            result.append(nums1[i])
        i += 1

    else:

        if len(result) == 0 or result[-1] != nums2[j]:
            result.append(nums2[j])
        j += 1


while i < n:

    if len(result) == 0 or result[-1] != nums1[i]:
        result.append(nums1[i])
    i += 1

while j < m:

    if len(result) == 0 or result[-1] != nums2[j]:
        result.append(nums2[j])
    j += 1

print(result)


"""
Write a program to merge two sorted arrays into a single sorted array without duplicates.
"""


cities1 = ["Bhopal", "Chennai", "Kolkata", "Ludhiyana", "Nanital", "Pune"]
cities2 = ["Agra", "Champawat", "Delhi", "Gujrat", "Jaipur", "Mumbai"]

result = []

i = 0
j = 0

while i < len(cities1) and j < len(cities2):

    if cities1[i] <= cities2[j]:
        result.append(cities1[i])
        i += 1

    else:
        result.append(cities2[j])
        j += 1

while i < len(cities1):
    result.append(cities1[i])
    i += 1

while j < len(cities2):
    result.append(cities2[j])
    j += 1

print(result)


"""
Write a program to merge two sorted lists of countries into a single sorted list without duplicates.
"""


countries1 = ["Australia", "Canada", "France", "India"]
countries2 = ["Brazil", "China", "Germany", "Japan"]

result = []

i = 0
j = 0

while i < len(countries1) and j < len(countries2):

    if countries1[i] <= countries2[j]:
        if len(result) == 0 or result[-1] != countries1[i]:
            result.append(countries1[i])
        i += 1

    else:
        if len(result) == 0 or result[-1] != countries2[j]:
            result.append(countries2[j])
        j += 1

while i < len(countries1):
    if len(result) == 0 or result[-1] != countries1[i]:
        result.append(countries1[i])
    i += 1

while j < len(countries2):
    if len(result) == 0 or result[-1] != countries2[j]:
        result.append(countries2[j])
    j += 1

print(result)


"""
Write a program to search for a target element in an array using Linear Search.
"""

nums = [5, 3, 9, 8, 1, 6, 4, -10, -100]
target = -100

n = len(nums)


def linear_search(nums, target):
    for i in range(0, n):

        if nums[i] == target:
            return i

    return -1


print(linear_search(nums, target))


"""
WAP to print "Gulaaboo" 8 times using recursion.
"""

count = [0]


def func():
    if count[0] == 8:
        return

    count[0] = count[0] + 1
    func()
    print("Gulaaboo")


func()


"""
Write a program to print 'X' N times using recursion with parameters.
"""


def func(x, n):
    if n == 0:
        return

    print(x)

    func(x, n - 1)


func(28, 42)


"""
WAP to print numbers from 29 to 64 using recursion with parameters.
"""


def func(i, n):
    if i > n:
        return

    print(i)
    func(i + 1, n)


func(29, 64)


"""
Write a program to check whether an array is sorted in ascending order or not.
"""

nums = [12, 23, 34, 45, 56, 67, 78, 89, 90, 100]


def isSorted(nums):

    n = len(nums)

    for i in range(0, n - 1):
        if nums[i] > nums[i + 1]:
            return False

    return True


print(isSorted(nums))


# Or


nums = [45, 32, 34, 11, 45, 76, 99, 65, 78, 89, 21, 14, 36, 88]


def isSorted(nums):

    n = len(nums)

    for i in range(0, n - 1):
        if nums[i] > nums[i + 1]:
            return False

    return True


print(isSorted(nums))


"""
Write a program to sort a list in ascending order using Selection Sort.

"""


def selection_sort(nums):
    n = len(nums)

    for i in range(0, n):
        mini_index = i

        for j in range(i + 1, n):
            if nums[j] < nums[mini_index]:
                mini_index = j

        nums[i], nums[mini_index] = nums[mini_index], nums[i]


nums = [23, 12, 45, 54, 66, 99, 90, 87, 21, 34, 55]

selection_sort(nums)

print(nums)


"""
Write a program to sort a list of names in alphabetical order using Insertion Sort.
"""

names = ["Ravi", "Samer", "Sohail", "Arbaaz", "Ambani", "Saif", "Nitin", "Zeshan"]

n = len(names)

for i in range(1, n):
    key = names[i]
    j = i - 1

    while j >= 0 and names[j] > key:
        names[j + 1] = names[j]
        j -= 1

    names[j + 1] = key

print(names)


"""
Write a program to find the missing number in an array containing n distinct numbers from the range 0 to n.
Use a Frequency Map to identify the missing number.
"""

nums = [5, 8, 1, 2, 3, 12, 11, 10, 7, 4]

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
Write a program to find the missing number in an array.
"""

nums = [1, 2, 3, 11, 6, 12, 15, 19, 19, 5, 8]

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

nums = [0, 8, 6, 1, 2, 3, 5, 7]

n = len(nums)

total = n * (n + 1) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)


"""
Write a program to find the missing number in an array using the Optimal Approach.
"""


nums = [1, 2, 3, 4, 5, 7, 8, 9, 10]

n = len(nums)

total = (n + 1) * (n + 2) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)


"""
WAP to find the missing number in an array using Frequency Map.
"""

nums = [0, 1, 2, 3, 5, 6, 7, 8]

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
WAP to find the missing number in an array using Frequency Map.
"""

nums = [0, 1, 2, 3, 4, 5, 6, 7, 9]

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
WAP to find the missing number in an array using the Optimal Approach.
"""

nums = [11, 12, 13, 15, 16, 17, 18, 19, 20]

n = len(nums)

total = (n + 1) * (11 + 20) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)


"""
WAP to find the missing number in an array using the Optimal Approach.
"""

nums = [20, 21, 22, 24, 25, 26, 27, 28, 29, 30]

n = len(nums)

total = (n + 1) * (20 + 30) // 2

array_sum = sum(nums)

missing = total - array_sum

print(missing)


"""
Write a program to find the maximum consecutive ones in an array.
"""

nums = [3, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 3, 0, 0, 3, 3, 0, 3, 3, 3, 1, 1, 1, 3]

count = 0
max_count = 0

for i in range(0, len(nums)):

    if nums[i] == 3:
        count += 1

    else:
        max_count = max(max_count, count)
        count = 0

max_count = max(max_count, count)

print(max_count)


"""
Write a program to find the maximum consecutive ones in an array.
"""

nums = [6, 6, 0, 0, 6, 6, 6, 6, 6, 6, 6, 6, 0, 0, 0, 6]


count = 0
max_count = 0

for i in range(0, len(nums)):

    if nums[i] == 6:
        count += 1

    else:
        max_count = max(max_count, count)
        count = 0

max_count = max(max_count, count)

print(max_count)


"""
Write a program to solve the Two Sum problem using Brute Force.
"""

# Brute Approach Solution

nums = [11, 4, 16, 8, 13, 7, 2, 19]

n = 8
target = 20

for i in range(0, n - 1):

    for j in range(i + 1, n):

        if nums[i] + nums[j] == target:
            print([i, j])


"""
Write a program to solve the Two Sum problem using Brute Force.
"""

# Brute Approach Solution

nums = [17, 6, 23, 9, 14, 11, 5, 20]

n = 8
target = 29

for i in range(0, n - 1):

    for j in range(i + 1, n):

        if nums[i] + nums[j] == target:
            print([i, j])


"""
Write a program to solve the Two Sum problem using Optimal Approach.
"""

nums = [14, 6, 11, 8, 3, 17, 5, 9]

target = 20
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

nums = [16, 5, 12, 7, 3, 14, 9, 2]

target = 19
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

nums = [22, 8, 15, 4, 11, 6, 19, 3]

target = 26
n = len(nums)
hash_map = {}

for i in range(0, n):

    remaining = target - nums[i]

    if remaining in hash_map:
        print([hash_map[remaining], i])

    hash_map[nums[i]] = i


"""
Write a program to find the maximum subarray sum using Brute Force.
"""

nums = [-5, -2, -8, -1, -3]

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

nums = [-6, 2, -1, 4, -2, 3, -5, 7]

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

nums = [6, -4, 3, 5, -2, 4, -7, 2]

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

nums = [-10, -3, -7, -2, -9, -5, -4, -1]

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

nums = [-15, 8, 11, -6, 13, -4, 5, -9]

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
Write a program to find the maximum subarray sum using Brute Force.
"""

nums = [25, -8, 15, -4, 12, -6, 9, -10]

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
Write a program to find the maximum profit by buying and selling a stock using Brute Force.
"""

prices = [100, 55, 30, 45, 90, 20, 105]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


"""
Write a program to find the maximum profit by buying and selling a stock using Brute Force.
"""


prices = [150, 90, 65, 40, 120, 80, 130]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


"""
Write a program to find the maximum profit by buying and selling a stock using Optimal Approach.
"""

prices = [200, 120, 75, 50, 140, 90, 160]

n = len(prices)

min_price = float("inf")
max_profit = 0

for i in range(0, n):

    min_price = min(min_price, prices[i])

    max_profit = max(max_profit, prices[i] - min_price)

print(max_profit)


"""
Write a program to find the maximum profit by buying and selling a stock using Optimal Approach.
"""

prices = [180, 95, 60, 35, 125, 80, 150]

n = len(prices)

min_price = float("inf")
max_profit = 0

for i in range(0, n):

    min_price = min(min_price, prices[i])

    max_profit = max(max_profit, prices[i] - min_price)

print(max_profit)


"""
Write a program to find the maximum profit by buying and selling a stock.
"""

# Brute Force

prices = [180, 100, 65, 35, 145, 90, 195]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


# Optimal Approach

prices = [180, 100, 65, 35, 145, 90, 195]

n = len(prices)

min_price = float("inf")
max_profit = 0

for i in range(0, n):

    min_price = min(min_price, prices[i])

    max_profit = max(max_profit, prices[i] - min_price)

print(max_profit)


"""
WAP to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [-72, 145, 38, -91, -56, 210]

pos = []
neg = []

for i in range(0, len(nums)):
    if nums[i] > 0:
        pos.append(nums[i])
    else:
        neg.append(nums[i])

for i in range(0, len(nums) // 2):
    nums[2 * i] = pos[i]
    nums[(2 * i) + 1] = neg[i]

print(nums)


"""
WAP to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [-185, 420, -95, -310, 275, 160]

pos = []
neg = []

for i in range(0, len(nums)):
    if nums[i] > 0:
        pos.append(nums[i])
    else:
        neg.append(nums[i])

for i in range(0, len(nums) // 2):
    nums[2 * i] = pos[i]
    nums[(2 * i) + 1] = neg[i]

print(nums)


"""
WAP to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [735, -412, -86, 925, 168, -573]

pos = []
neg = []

for i in range(0, len(nums)):
    if nums[i] > 0:
        pos.append(nums[i])
    else:
        neg.append(nums[i])

for i in range(0, len(nums) // 2):
    nums[2 * i] = pos[i]
    nums[(2 * i) + 1] = neg[i]

print(nums)
