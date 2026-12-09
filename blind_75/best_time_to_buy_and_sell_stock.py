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