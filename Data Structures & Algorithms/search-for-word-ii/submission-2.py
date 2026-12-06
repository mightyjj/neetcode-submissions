class PrefixTree:
    def __init__(self):
        self.trie = {}
    
    def add_word(self, word):
        curr = self.trie
        for char in word:
            if char not in curr:
                curr[char] = {}
            
            curr = curr[char]
        
        curr["/"] = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        res = []

        prefix_tree = PrefixTree()

        for word in words:
            prefix_tree.add_word(word)

        def dfs(r, c, curr):
            if (not 0 <= r < ROWS or
                not 0 <= c < COLS or
                board[r][c] not in curr):
                return
            
            char = board[r][c]
            curr = curr[char]

            if ("/" in curr):
                res.append(curr["/"])
                del curr["/"]
            
            board[r][c] = "#"

            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                dfs(r_new, c_new, curr)
            
            board[r][c] = char
            


        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, prefix_tree.trie)
            
        return res
