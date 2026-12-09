class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        size = [1] * n

        def find(node):
            res = node

            while res != parent[res]:
                parent[res] = parent[parent[res]]
                res = parent[res]
            
            return res
        
        def union(node1, node2):
            parent1, parent2 = find(node1), find(node2)

            if parent1 == parent2:
                return 0
            
            if size[parent1] > size[parent2]:
                size[parent1] += size[parent2]
                parent[parent2] = parent1
            else:
                size[parent2] += size[parent1]
                parent[parent1] = parent2
            
            return 1

    
        res = n
        for a, b in edges:
            res -= union(a, b)
        
        return res