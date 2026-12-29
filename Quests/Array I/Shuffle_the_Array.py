class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]: 
        shuff = []
        for i in range(n): 
            shuff.append(nums[i])
            shuff.append(nums[n+i]) 
        return shuff 
        