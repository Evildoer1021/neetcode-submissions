class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        profits = set()
        while l < len(prices) - 1:
            profit = prices[r] - prices[l]
            if profit < 0:
                l += 1
                print(f"l: {l}")
                if l == r:
                    r += 1
                    print(f"r: {r}")
                continue
            print("profit: ", profit)
            if profit not in profits:
                profits.add(profit)    
            print(f"r: {r}")
            if r == len(prices) - 1:
                l += 1
                print(f"l: {l}")
                r = l + 1
                print(f"r: {r}")
                continue
            r += 1
        if profits:
            max_profit = max(profits)
            return max_profit
        else:
            return 0
