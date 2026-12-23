class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        min_times = {} # node : min_time_to_node
        min_heap = [] # (total_dist_to_node, node)
        heapq.heappush(min_heap, (0, k))

        graph = collections.defaultdict(list)

        for u, v, t in times:
            graph[u].append((v, t))

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in min_times:
                continue
            
            min_times[node] = time

            for neigh, neigh_time in graph[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (time + neigh_time, neigh))
        
        return max(min_times.values()) if len(min_times) == n else -1