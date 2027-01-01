class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        num_small = [0] * len(nums)
        for i in range(len(nums)): 
            for j in range(len(nums)): 
                if (j!= i) and (nums[j] < nums[i]): 
                    num_small[i] +=1 
        return num_small