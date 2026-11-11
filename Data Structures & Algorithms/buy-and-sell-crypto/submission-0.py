class Solution:
    def maxProfit(self, prices: List[int]) -> int:
     
        best = 0

        for left in range(len(prices)):
            for right in range(left +1, len(prices)):
                
                
                profit = prices[right] - prices[left]
                best = max(best, profit)

        
        return best

     