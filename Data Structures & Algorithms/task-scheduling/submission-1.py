class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}

        for task in tasks:
            counts[task] = counts.get(task, 0) + 1
        
        max_heap = [-cnt for task, cnt in counts.items()]
        heapq.heapify(max_heap)
        queue = collections.deque() # count, time_available_to_work_on
        time = 0
        while max_heap or queue:
            if max_heap:
                count = heapq.heappop(max_heap)
                count += 1
                if count < 0:
                    queue.append((count, time + n))
            
            while queue and queue[0][1] <= time:
                heapq.heappush(max_heap, queue.pop()[0])
            time += 1
        
        return time