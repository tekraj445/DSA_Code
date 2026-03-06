def maxProfit(max_trades, daily_prices):
    if not daily_prices or max_trades == 0:
        return 0

    buy = [-10**9] * (max_trades + 1)
    sell = [0] * (max_trades + 1)

    for price in daily_prices:
        for t in range(1, max_trades + 1):
            buy[t] = max(buy[t], sell[t-1] - price)
            sell[t] = max(sell[t], buy[t] + price)

    return sell[max_trades]

def main():
    max_trades = 2
    daily_prices = [2000, 4000, 1000]

    print("Maximum Profit:", maxProfit(max_trades, daily_prices))

if __name__ == "__main__":
    main()
