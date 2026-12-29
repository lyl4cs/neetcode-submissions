class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        import heapq

        h = [-x for x in stones]
        heapq.heapify(h)

        while len(h) > 1:
            first = -heapq.heappop(h)
            second = -heapq.heappop(h)
            if first != second:
                heapq.heappush(h, -(first - second))
        
        if len(h) == 1:
            return -h[0]
        else:
            return 0