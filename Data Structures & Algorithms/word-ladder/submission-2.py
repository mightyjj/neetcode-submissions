class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set: 
            return 0

        if beginWord in word_set: 
            word_set.remove(beginWord)

        m = len(beginWord)
        lowercase_alpha = "abcdefghijklmnopqrstuvwxyz"
        queue = collections.deque()
        queue.append((beginWord, 1))

        while queue:
            word, steps = queue.popleft()
            if word == endWord:
                return steps
            
            for i in range(m):
                for c in lowercase_alpha:
                    if c == word[i]:
                        continue
                    
                    new_word = word[:i] + c + word[i + 1:]
                    if new_word in word_set:
                        word_set.remove(new_word)
                        queue.append((new_word, steps + 1))
        return 0