class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)

        for a, b, t in times:
            graph[a].append((b, t))

        min_heap = []
        heapq.heappush(min_heap, (0, k))
        min_times = {}

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if node in min_times:
                continue
            
            min_times[node] = time

            for neigh, neigh_time in graph[node]:
                if neigh not in min_times:
                    heapq.heappush(min_heap, (time + neigh_time, neigh))
            
        if len(min_times) != n:
            return -1
        else:
            return max(min_times.values())
            

