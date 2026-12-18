class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def get_distance(word, next_word):
            count = 0

            for i in range(len(word)):
                if word[i] != next_word[i]:
                    count += 1
            
            return count

        word_set = set(wordList)

        if endWord not in word_set:
            return 0
        
        if beginWord in word_set:
            word_set.remove(beginWord)
        
        queue = collections.deque()
        queue.append((beginWord, 1))

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps

            for candidate in word_set.copy():
                if get_distance(word, candidate) == 1:
                    queue.append((candidate, steps + 1))
                    word_set.remove(candidate)
        
        return 0
