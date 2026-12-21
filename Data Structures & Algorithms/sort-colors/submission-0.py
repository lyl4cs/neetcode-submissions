class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = [0,0,0]

        for x in nums:
            if x == 0:
                counts[0] += 1
            elif x == 1:
                counts[1] += 1
            else:
                counts[-1] += 1
        
        nums[:] = [0] * counts[0] + [1] * counts[1] + [2] * counts[-1]

        
