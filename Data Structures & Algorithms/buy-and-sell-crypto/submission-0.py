class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            if i + 1 >= len(prices):
                break
            for j in range(i + 1, len(prices)):
                dif = max(prices[j:]) - prices[i]
                if dif > profit:
                    profit = dif
        return profit











