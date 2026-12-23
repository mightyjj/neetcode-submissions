class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c : set() for w in words for c in w}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            min_len = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            
            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        UNVISITED, VISITING, VISITED = 0, 1, 2
        states = {c : UNVISITED for c in adj}
        res = []

        def dfs(c):
            if states[c] == VISITING:
                return False
            elif states[c] == VISITED:
                return True
            
            states[c] = VISITING

            for neigh in adj[c]:
                if not dfs(neigh):
                    return False

            states[c] = VISITED
            res.append(c)
            return True
        
        for c in adj:
            if not dfs(c):
                return ""
        
        return "".join(res[::-1])