class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amounts = [amount+1] *(amount+1)
        amounts[0] = 0

        for i in range(1,amount+1):
            for c in coins:
                if i - c >= 0:
                    amounts[i] = min(amounts[i],amounts[i-c] + 1)
        print(amounts)
        return amounts[amount] if amounts[amount] != amount+1 else -1