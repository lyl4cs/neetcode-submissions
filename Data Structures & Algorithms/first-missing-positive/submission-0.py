class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        sett = set()
        for x in nums:
            sett.add(x)

        for i in range(1, len(nums) + 2):
            if i not in sett:
                return i


        