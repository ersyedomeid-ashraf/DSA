"""
Write a program to rearrange array element by sign
"""

# Brute Force Approach

nums = [5, 10, -3, -1, -10, 6]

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
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [12, -5, 8, -3, 15, -9]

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
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [42, -17, 63, -28, 91, -35]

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
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [250, -135, 480, -220, 390, -175]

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
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Optimal Approach

nums = [5, 10, -3, -1, -10, 6]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:

        result[posIndex] = nums[i]
        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)


"""
WAP to rearrange array elements alternately by positive and negative signs.
"""

# Optimal Approach

nums = [85, -42, -16, 73, 29, -58]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:
        result[posIndex] = nums[i]

        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)


"""
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [340, -125, -65, 280, 195, -410]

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


# Optimal Approach

nums = [340, -125, -65, 280, 195, -410]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:
        result[posIndex] = nums[i]
        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)


"""
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [-45, 120, 85, -32, -76, 210]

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


# Optimal Approach

nums = [-45, 120, 85, -32, -76, 210]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:
        result[posIndex] = nums[i]
        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)


"""
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [-18, -63, 92, 41, -27, 75]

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


# Optimal Approach

nums = [-18, -63, 92, 41, -27, 75]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:
        result[posIndex] = nums[i]
        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)


"""
Write a program to rearrange array elements alternately by positive and negative signs.
"""

# Brute Force Approach

nums = [84, -29, 53, -96, -11, 38]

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


# Optimal Approach

nums = [84, -29, 53, -96, -11, 38]

n = len(nums)
result = [0] * n

posIndex, negIndex = 0, 1

for i in range(0, n):
    if nums[i] >= 0:
        result[posIndex] = nums[i]
        posIndex += 2

    else:
        result[negIndex] = nums[i]
        negIndex += 2

print(result)
