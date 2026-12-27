class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)

        for a, b, t in times:
            graph[a].append((b, t))
        
        min_times = {}
        min_heap = []
        heapq.heappush(min_heap, (0, k))

        while min_heap:
            time, node = heapq.heappop(min_heap)
            
            if node in min_times:
                continue
            
            min_times[node] = time

            if len(min_times) == n:
                return max(min_times.values())
            
            for neigh, neigh_time in graph[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (neigh_time + time, neigh))
        
        return -1