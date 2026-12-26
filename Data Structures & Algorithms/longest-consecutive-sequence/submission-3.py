class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # this is mpt LIS DP, this is in fact we can just sort the array and have a rolling window of the lonest subsequence 
        if not nums: return 0
        nums.sort()
        l = 0 
        maxout = 1
        same  = 0 
        print(nums)
        for r in range(1,len(nums)): 
            if nums[r]-nums[r-1] > 1: 
                l = r
                same = 0
            elif nums[r]-nums[r-1] == 0: same += 1
            maxout = max(maxout, r-l+1 - same)
        return maxout