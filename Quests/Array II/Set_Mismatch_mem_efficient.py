class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums) 
        exact_sum = (n*(n+1)//2) 
        result_sum = sum(nums) 
        diff = int(exact_sum - result_sum)  
        for i in range(len(nums)): 
            for j in range(i+1, len(nums)):
                if (nums[j] == nums[i]):
                        return [nums[j], nums[j]+diff]