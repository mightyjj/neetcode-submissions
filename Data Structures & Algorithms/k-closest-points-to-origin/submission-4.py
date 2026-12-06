class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []

        for x, y in points:
            dist = math.sqrt(x ** 2 + y ** 2)
            heapq.heappush(max_heap, (-dist, x, y))

            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        heapq.heapify(max_heap)

        res = []
        while len(res) < k:
            dist, x, y = heapq.heappop(max_heap)
            res.append([x, y])
        
        return res

