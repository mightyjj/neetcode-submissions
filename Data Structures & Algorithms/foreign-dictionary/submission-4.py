class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        order = {c : set() for w in words for c in w}

        for i in range(1, len(words)):
            w1, w2 = words[i - 1], words[i]

            min_len = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            
            for j in range(min_len):
                if w1[j] != w2[j]:
                    order[w1[j]].add(w2[j])
                    break
        
        UNVISITED, VISITING, VISITED = 0, 1, 2

        states = {c : UNVISITED for c in order}
        res = []

        def dfs(i):
            if states[i] == VISITING:
                return False
            elif states[i] == VISITED:
                return True
            
            states[i] = VISITING

            for neigh in order[i]:
                if not dfs(neigh):
                    return False
            
            states[i] = VISITED
            res.append(i)
            return True
        
        for c in order:
            if not dfs(c):
                return ""
            
        return "".join(res[::-1])