class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # We are building up from amount = k starting from 0 which has one way of writing it 
        # our recursive relationship is i: k ammount, j: the coin under consideration
        #memo[i][j] += memo[k-coins[i]][j-1]


        memo = [[1 if i == 0 else 0 for j in range(len(coins)+1)] for i in range(amount +1)]

        for i in range(1, amount+1):
            for j in range(1, len(coins)+1):
                memo[i][j] = memo[i][j-1] # since at the minimum we can do it with the same number of coins as before 
                if amount - coins[j-1] > -1:
                    memo[i][j] += memo[i-coins[j-1]][j]
        return memo[amount][len(coins)]