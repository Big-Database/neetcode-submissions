from collections import defaultdict
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        dp = [defaultdict(int) for i in range(len(nums)+1)]
        dp[0][0] = 1


        for i in range(len(nums)): 
            for total, count in dp[i].items(): 
                dp[i + 1][total + nums[i]] += count
                dp[i + 1][total - nums[i]] += count 

        return dp[len(nums)][target]



        # memo map, 
        # dp = defaultdict(int)

        # def backtrack(i, total): 
        #     if i == len(nums):
        #         return 1 if total == target else 0
        #     if (i, total) in dp: 
        #         return dp[(i,total)]

        #     dp[(i,total)] = backtrack(i+1, total - nums[i]) + backtrack(i+1, total + nums[i])

        #     return dp[(i,total)]
        
        # return backtrack(0, 0)
            