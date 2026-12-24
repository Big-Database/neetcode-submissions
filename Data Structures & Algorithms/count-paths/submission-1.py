class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[0 if i != 0 and j != 0 else 1 for i in range(n)] for j in range(m)]
        for i in range(1,m):
            for j in range(1,n): 
                memo[i][j] = memo[i-1][j] + memo[i][j-1]
        return memo[m-1][n-1]


