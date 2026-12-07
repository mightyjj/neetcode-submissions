class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)

        for a, b, t in times:
            adj[a].append((b, t))
        
        min_times = {} # node : time
        min_heap = [] # time : node
        heapq.heappush(min_heap, (0, k))

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in min_times:
                continue
            
            min_times[node] = time
            
            for neigh, neigh_time in adj[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (neigh_time + time, neigh))

        return max(min_times.values()) if len(min_times) == n else -1