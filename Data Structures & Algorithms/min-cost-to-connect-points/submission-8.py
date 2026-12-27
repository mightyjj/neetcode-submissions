class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        graph = collections.defaultdict(list)

        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]

                dist = abs(x2 - x1) + abs(y2 - y1)

                graph[i].append((dist, j))
                graph[j].append((dist, i))
        
        min_heap = []
        heapq.heappush(min_heap, (0, 0))
        res = 0
        visited = set()

        while min_heap:
            dist, point = heapq.heappop(min_heap)

            if point in visited:
                continue
            
            visited.add(point)

            res += dist

            for neigh_dist, neigh in graph[point]:
                if neigh not in visited:
                    heapq.heappush(min_heap, (neigh_dist, neigh))
        
        return res


