class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)

        for a, b, w in times:
            graph[a].append((b, w))

        min_times = {}
        min_heap = []
        heapq.heappush(min_heap, (0, k)) # (distance from source to node, node)

        while min_heap:
            dist, node = heapq.heappop(min_heap)

            if node in min_times:
                continue
            
            min_times[node] = dist

            for neigh, neigh_dist in graph[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (dist + neigh_dist, neigh))

        if len(min_times) == n:
            return max(min_times.values())
        else:
            return -1