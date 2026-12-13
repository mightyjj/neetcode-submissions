class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        m = len(beginWord)

        def distance(word1, word2):
            diff = 0
            for i in range(m):
                if word1[i] != word2[i]:
                    diff += 1
            return diff
        
        def get_neighbors(word):
            neigh = []
            for neighbor in wordList:
                if distance(word, neighbor) == 1:
                    neigh.append(neighbor)
            return neigh
        
        queue = collections.deque()
        queue.append((beginWord, 1))
        seen = set()
        seen.add(beginWord)

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps
            
            for neigh in get_neighbors(word):
                if neigh not in seen:
                    seen.add(neigh)
                    queue.append((neigh, 1 + steps))

        return 0