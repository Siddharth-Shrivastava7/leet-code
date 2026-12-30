class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        # number which is missing
        n = len(nums) 
        ord_set = set(range(1, n+1)) 
        diff = [x for x in ord_set if x not in nums] 

        # duplicate num find
        count = {}
        dupli = 0 
        for num in nums: 
            count[num] = count.get(num, 0) + 1
            if count[num] == 2: 
                dupli = num

        return [dupli, diff[0]]