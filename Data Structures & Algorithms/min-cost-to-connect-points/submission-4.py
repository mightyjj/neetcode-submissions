class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        min_heap = []
        heapq.heappush(min_heap, (0, 0)) # cost, node
        visited = set()

        graph = collections.defaultdict(list)

        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]

                dist = abs(x1 - x2) + abs(y1 - y2)

                graph[i].append((dist, j))
                graph[j].append((dist, i))

        res = 0
        while min_heap and len(visited) < len(points):
            cost, node = heapq.heappop(min_heap)

            if node in visited:
                continue
            
            res += cost
            visited.add(node)
            
            for neigh_cost, neigh in graph[node]:
                if neigh not in visited:
                    heapq.heappush(min_heap, (neigh_cost, neigh))
        
        return res