class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        from collections import defaultdict

        counts = defaultdict(int)

        for x in nums:
            counts[x] +=1

        return max(counts, key = counts.get)
            

