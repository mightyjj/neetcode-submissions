class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        graph = collections.defaultdict(list)

        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]

                dist = abs(x1 - x2) + abs(y1 - y2)

                graph[i].append((dist, j))
                graph[j].append((dist, i))
            
        min_heap = []
        heapq.heappush(min_heap, (0, 0)) # dist, point
        visited = set()
        res = 0

        while min_heap and len(visited) != len(points):
            dist, point = heapq.heappop(min_heap)

            if point in visited:
                continue
            
            res += dist
            visited.add(point)

            for neigh_dist, neigh in graph[point]:
                if neigh not in visited:
                    heapq.heappush(min_heap, (neigh_dist, neigh))
        
        return res