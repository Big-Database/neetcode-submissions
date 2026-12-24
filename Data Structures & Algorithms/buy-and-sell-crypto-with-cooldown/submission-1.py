class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # we are going to track states 
        if len(prices) < 2: return 0
        buy = [0]*(len(prices))
        sell = [0]*(len(prices))
        buy[0] = -prices[0]
        for i in range(1,len(prices)):
            buy[i] = max(sell[i-2]-prices[i], buy[i-1])
            sell[i] = max(buy[i-1]+prices[i], sell[i-1])
        
        return sell[-1]