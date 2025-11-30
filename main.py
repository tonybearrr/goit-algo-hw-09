"""Coin change problem: greedy vs dynamic programming"""
import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    """Greedy algorithm for coin change"""
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin
    return result


def find_min_coins(amount):
    """Dynamic programming for minimum coins"""
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    remaining = amount
    while remaining > 0:
        coin = coin_used[remaining]
        result[coin] = result.get(coin, 0) + 1
        remaining -= coin

    return result


if __name__ == "__main__":
    test_amount = 113

    greedy_result = find_coins_greedy(test_amount)
    dp_result = find_min_coins(test_amount)

    print(f"Change amount: {test_amount}")
    print(f"Greedy algorithm result: {greedy_result}")
    print(f"DP algorithm result:     {dp_result}")

    print("\nPerformance algorithms comparison (avarage time per 1000 runs):")
    print("-" * 60)

    test_amounts = [113, 500, 1000, 5000]
    for test_sum in test_amounts:
        greedy_time = timeit.timeit(lambda s=test_sum: find_coins_greedy(s), number=1000)
        dp_time = timeit.timeit(lambda s=test_sum: find_min_coins(s), number=1000)
        print(f"Amount {test_sum:5d}: Greedy {greedy_time:.6f}s, DP {dp_time:.6f}s, Ratio {dp_time/greedy_time:.2f}x")
