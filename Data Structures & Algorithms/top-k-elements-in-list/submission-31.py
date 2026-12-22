class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        freq = defaultdict(int)
        result = []
        for x in nums:
            freq[x] += 1
        
        buckets = []
        for i in range(len(nums)+1):
            buckets.append([])
        
        for num,count in freq.items():
            buckets[count].append(num)
        
        for i in range(len(buckets)-1,-1,-1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result

        
        
        