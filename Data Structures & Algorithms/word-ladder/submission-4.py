class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def get_neighbors(word):
            res = []
            for next_word in wordList:
                if distance(word, next_word) == 1:
                    res.append(next_word)
            
            return res

        def distance(word1, word2):
            count = 0

            for i in range(len(word1)):
                if word1[i] != word2[i]:
                    count += 1
            
            return count

        queue = collections.deque()
        queue.append((beginWord, 1))
        seen = set()
        seen.add(beginWord)

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps
            
            neighbors = get_neighbors(word)

            for next_word in neighbors:
                if next_word not in seen:
                    queue.append((next_word, steps + 1))
                    seen.add(next_word)

        return 0
