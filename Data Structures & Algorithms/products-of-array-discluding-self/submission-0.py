class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # we want each element to be the product of the array except nums, and we want to do this without using the division operation. whenever we multiply it will consist of the left and the right so then 
        n = [1]*(len(nums))
        for i in range(1, len(nums)): 
            n[i] = n[i-1] * nums[i-1]

        product = 1
        
        for i in range(len(nums)-1,-1,-1):
            n[i] *= product
            product *= nums[i]
        return n