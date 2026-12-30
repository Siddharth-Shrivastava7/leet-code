class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen_prev = [False] * (len(nums) + 1)
        dupli = 0
        for num in nums:
            if seen_prev[num]:
                dupli = num
            seen_prev[num] = True

        return [dupli, seen_prev.index(False, 1)]