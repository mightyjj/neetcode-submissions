class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        visited = [False] * n
        visited[0] = True

        adj = collections.defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        queue = collections.deque()
        queue.append(0)

        while queue:
            node = queue.popleft()

            for neigh in adj[node]:
                if visited[neigh] == False:
                    queue.append(neigh)
                    visited[neigh] = True
        
        return all(visited)