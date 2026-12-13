class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)

        if beginWord in word_set:
            word_set.remove(beginWord)
        
        if endWord not in word_set:
            return 0
        
        queue = collections.deque()
        queue.append((beginWord, 1))

        lowercase_alpha = "abcdefghijklmnopqrstuvwxyz"

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps
            
            for i in range(len(word)):
                for char in lowercase_alpha:
                    new_word = word[:i] + char + word[i + 1:]
                    
                    if new_word in word_set:
                        word_set.remove(new_word)
                        queue.append((new_word, steps + 1))

        return 0
