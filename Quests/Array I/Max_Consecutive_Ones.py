class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_ones = 0; best_max = 0 
        for num in nums: 
            if num == 1:
                max_ones += 1
            else: 
                max_ones = 0 
            if best_max < max_ones:
                best_max = max_ones
        return best_max