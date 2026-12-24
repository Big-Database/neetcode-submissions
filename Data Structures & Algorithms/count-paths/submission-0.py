class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # we want to find the number of unique paths so where one vertex is essentially different. Notive how for each path we can only ever go right or down to reach out target since we are starting from the top right corner so then 
        memo = [[0 if i != 0 and j != 0 else 1 for i in range(n)] for j in range(m)]
        # my base case is that there is one unique path to my current block 
        # my memo table is each square holds the maximum number of unique paths to that block 
        print(memo)
        for i in range(1,m):
            for j in range(1,n): 
                memo[i][j] = memo[i-1][j] + memo[i][j-1]
        return memo[m-1][n-1]


        