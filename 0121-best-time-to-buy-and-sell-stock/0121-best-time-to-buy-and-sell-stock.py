class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        small=prices[0]
        profit=0
        for i in prices:
            if i<small:
                small=i
            profit=max(profit,i-small)
        return profit        
        
        