class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []

        UNVISITED, VISITING, VISITED = 0, 1, 2

        states = [UNVISITED] * numCourses

        adj = collections.defaultdict(list)

        for a, b in prerequisites:
            adj[a].append(b)

        def dfs(i):
            if states[i] == VISITING:
                return False
            elif states[i] == VISITED:
                return True
            
            states[i] = VISITING

            for neigh in adj[i]:
                if not dfs(neigh):
                    return False
                
            states[i] = VISITED
            res.append(i)
            return True

        
        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return res