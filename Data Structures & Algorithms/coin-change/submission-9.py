class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}

        def dfs(total):
            if total == 0:
                return 0
            
            if total in cache:
                return cache[total]

            res = float('inf')
            for c in coins:
                if total - c >= 0:
                    res = min(res, dfs(total - c) + 1)
            cache[total] = res
            return res
        
        minCoins = dfs(amount)
        return -1 if minCoins >= 1e9 else minCoins



