class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        from collections import defaultdict
        result = []
        counts = defaultdict(int)

        for x in nums:
            counts[x] += 1
        
        for key,value in counts.items():
            if value > len(nums) / 3:
                result.append(key)

        return result
