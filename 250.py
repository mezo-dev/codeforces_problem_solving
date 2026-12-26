



# 7 1 5 3 6 4
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = prices[0] # 7
        profit = 0

        for price in prices:

            if price < buy:

                buy = price # 1
            else:

                profit = max(profit, price - buy)
                
        return profit


obj = Solution()
prices = list(map(int, input().split()))
print(obj.maxProfit(prices))