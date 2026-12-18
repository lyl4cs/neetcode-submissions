class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        result = []
        frequency = defaultdict(int)
        for x in nums:
            frequency[x] += 1
        bucket = []
        for _ in range(len(nums) + 1):
            bucket.append([])
        for num,count in frequency.items():
            bucket[count].append(num)
        for i in range(len(bucket)-1,0,-1):
            for number in bucket[i]:
                result.append(number)
            if len(result) == k:
                return result                
