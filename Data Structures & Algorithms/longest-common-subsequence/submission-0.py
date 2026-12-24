class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # we want the longest common subsequence in both strings, since we don't know if the currently picked character is the best one it's not greedy but we can break down the problem into k characters at a time for both strings. 
        m = len(text1) + 1 
        n = len(text2) + 1
        memo = [[0 for i in range(n)] for i in range(m)]
        # Base case: is empty strings no characters match 
        # if 2 characters match then we add 1 to the previous which is j-1, i-1 
        # so this then compares from each possible output 

        for i in range(1, m):
            for j in range(1, n): 
                if text1[i-1] == text2[j-1]:
                    memo[i][j] = memo[i-1][j-1]+1 
                else: 
                    memo[i][j] = max(memo[i-1][j], memo[i][j-1], memo[i-1][j-1])
        print(memo)

        return memo[m-1][n-1]