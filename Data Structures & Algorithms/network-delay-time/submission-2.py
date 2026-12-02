class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)

        for a, b, t in times:
            adj[a].append((b, t))
        
        min_time = {}
        min_heap = [] # time, node
        heapq.heappush(min_heap, (0, k))

        while min_heap:
            time_to_node, node = heapq.heappop(min_heap)

            if node in min_time:
                continue
            
            min_time[node] = time_to_node
            
            for neigh, neigh_time in adj[node]:
                if neigh not in min_time:
                    heapq.heappush(min_heap, (time_to_node + neigh_time, neigh))
        
        return max(min_time.values()) if len(min_time) == n else -1