class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        if beginWord in word_set:
            word_set.remove(beginWord)
        
        queue = collections.deque()
        queue.append((beginWord, 1)) # word, steps
        alpha = "abcdefghijklmnopqrstuvwxyz"

        while queue:
            word, steps = queue.popleft()

            if word == endWord:
                return steps
            
            for i in range(len(word)):
                for a in alpha:
                    if word[i] == a:
                        continue
                    
                    new_word = word[:i] + a + word[i + 1:]
                    if new_word in word_set:
                        queue.append((new_word, steps + 1))
                        word_set.remove(new_word)

        return 0