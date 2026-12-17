class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict

        counts = defaultdict(int)

        for x in nums:
            counts[x] += 1
        sort = sorted(counts, key = counts.get , reverse = True)

        return sort[:k]