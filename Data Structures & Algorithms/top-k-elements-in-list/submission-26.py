class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        result = []
        counts = defaultdict(int)
        frequency = []
        for _ in range(len(nums)+1):
            frequency.append([])
        for x in nums:
            counts[x] += 1
        for num,count in counts.items():
            frequency[count].append(num)
        for i in range(len(frequency)-1,0,-1):
            for number in frequency[i]:
                result.append(number)
                if len(result) == k:
                    return result        

