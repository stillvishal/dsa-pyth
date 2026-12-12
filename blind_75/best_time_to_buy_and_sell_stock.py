#brute force

def maxProfit(prices):
        if not prices:
            return 0
        profitlist = []
    
        for i in range(len(prices)-1):
            perProfit = []
            for j in range(i+1,len(prices)):
                profit = prices[j] - prices[i]
                perProfit.append(profit)
            profitlist.append(max(perProfit))
        if profitlist:
            maxprofit= max(profitlist)
            if maxprofit >= 0:
                return maxprofit
            else:
                return 0
        else:
            return 0
        


a = maxProfit([1,24,52,12,2])
print(a)


#optimal
def maxProfit(prices):
    if not prices:
        return 0

    max_future = 0
    max_profit = 0

    # Walk backwards from the last day to the first day
    for price in reversed(prices):
        if price > max_future:
            max_future = price               # Best future selling price so far
        elif max_future - price > max_profit:
            max_profit = max_future - price  # Buy today, sell at max_future

    return max_profit