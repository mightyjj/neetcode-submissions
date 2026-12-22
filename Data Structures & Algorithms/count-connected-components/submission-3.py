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
            par1, par2 = find(node1), find(node2)

            if par1 == par2:
                return 0

            if size[par1] > size[par2]:
                size[par1] += size[par2]
                parent[par2] = par1
            else:
                size[par2] += size[par1]
                parent[par1] = par2
            
            return 1

        res = n
        for a, b in edges:
            res -= union(a, b)
        
        return res
