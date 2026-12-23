class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = {i : [] for i in range(len(points))} # i : list of [cost, node]
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]

                dist = abs(x1 - x2) + abs(y1 - y2)

                adj[i].append([dist, j])
                adj[j].append([dist, i])
        
        res = 0
        visited = set()
        min_heap = []
        heapq.heappush(min_heap, [0, 0]) # [cost, point]

        while len(visited) < len(points):
            cost, point = heapq.heappop(min_heap)

            if point in visited:
                continue
            
            res += cost

            visited.add(point)

            for neigh_cost, neigh in adj[point]:
                if neigh not in visited:
                    heapq.heappush(min_heap, [neigh_cost, neigh])
        
        return res