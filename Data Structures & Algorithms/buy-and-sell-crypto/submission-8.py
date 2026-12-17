import math 
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        l = 0
        r = 1
        while r != len(prices) and l<r:
            if prices[l]>prices[r]:
                l = r
            else:
                maxP = max(maxP, prices[r]-prices[l])
            r+=1
        return maxP