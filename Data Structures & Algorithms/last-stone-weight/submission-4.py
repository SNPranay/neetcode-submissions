class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = stones
        heapq.heapify_max(maxheap)

        while len(maxheap) > 1:
            x = heapq.heappop_max(maxheap)
            y = heapq.heappop_max(maxheap)

            if x > y:
                heapq.heappush_max(maxheap, x-y)
                heapq.heapify_max(maxheap)
            else:
                heapq.heapify_max(maxheap)
                continue
        
        if maxheap:
            return maxheap[0]
        return 0