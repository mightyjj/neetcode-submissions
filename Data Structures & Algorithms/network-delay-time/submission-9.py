class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)

        for a, b, t in times:
            graph[a].append((t, b)) # time_to_node, node
        
        min_times = {} # node : min_time_to_node
        min_heap = [] # dist_to_node, node
        heapq.heappush(min_heap, (0, k))

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in min_times:
                continue
            
            min_times[node] = time

            for neigh_time, neigh in graph[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (neigh_time + time, neigh))
        
        return max(min_times.values()) if len(min_times) == n else -1