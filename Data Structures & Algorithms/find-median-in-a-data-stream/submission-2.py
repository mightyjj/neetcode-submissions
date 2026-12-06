class MedianFinder:

    def __init__(self):
        self.min_heap, self.max_heap = [], []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.min_heap, -num)

        # if min_heap has bigger number than max_heap
        if self.min_heap and self.max_heap and -self.min_heap[0] > self.max_heap[0]:
            val = -heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, val)

        # if min_heap more elements than max_heap
        if len(self.min_heap) - len(self.max_heap) > 1:
            val = -heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, val)

        # if max_heap more elements than max_heap
        if len(self.max_heap) - len(self.min_heap) > 1:
            val = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, -val)
        

    def findMedian(self) -> float:
        if len(self.min_heap) > len(self.max_heap):
            return -self.min_heap[0]
        elif len(self.max_heap) > len(self.min_heap):
            return self.max_heap[0]
        else:
            return (-self.min_heap[0] + self.max_heap[0]) / 2
        