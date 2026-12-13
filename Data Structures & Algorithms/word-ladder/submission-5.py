class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def distance(word1, word2):
            count = 0

            for i in range(len(word1)):
                if word1[i] != word2[i]:
                    count += 1
            return count
        
        def get_neighbors(word):
            res = []
            for next_word in wordList:
                if distance(word, next_word) == 1:
                    res.append(next_word)
            return res
        
        queue = collections.deque()
        queue.append((beginWord, 1))
        seen = set()
        seen.add(beginWord)

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps
            
            neighbors = get_neighbors(word)

            for neigh in neighbors:
                if neigh not in seen:
                    seen.add(neigh)
                    queue.append((neigh, steps + 1))
        
        return 0





