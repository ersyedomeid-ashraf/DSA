"""
Write a program to find the maximum profit by buying and selling a stock using Brute Force.
"""

prices = [7, 2, 1, 5, 6, 4, 8]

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

prices = [10, 4, 8, 3, 12, 6, 15]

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


prices = [45, 20, 35, 10, 55, 30, 75]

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

prices = [7, 2, 1, 5, 6, 4, 8]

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

prices = [80, 40, 25, 60, 95, 30, 110]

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

prices = [7, 2, 1, 5, 6, 4, 8]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


# Optimal Approach

prices = [7, 2, 1, 5, 6, 4, 8]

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

prices = [120, 85, 40, 25, 90, 65, 140]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


# Optimal

prices = [120, 85, 40, 25, 90, 65, 140]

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

prices = [150, 80, 45, 30, 110, 70, 160]

n = len(prices)
max_profit = 0

for i in range(0, n):

    for j in range(i + 1, n):

        if prices[j] > prices[i]:

            p = prices[j] - prices[i]
            max_profit = max(max_profit, p)

print(max_profit)


# Optimal Approach

prices = [150, 80, 45, 30, 110, 70, 160]

n = len(prices)

min_price = float("inf")
max_profit = 0

for i in range(0, n):

    min_price = min(min_price, prices[i])

    max_profit = max(max_profit, prices[i] - min_price)

print(max_profit)
