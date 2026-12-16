class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hm = {}

        for i,x in enumerate(nums):
            secondVal = target - x
            if secondVal in hm:
                return [hm[secondVal], i]
            hm[x] = i