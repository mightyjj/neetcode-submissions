class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        def dfs(r, c, i):
            if i >= len(word): # means we were able to reach the end of the word
                return True

            if (not 0 <= r < ROWS or
                not 0 <= c < COLS or
                board[r][c] != word[i]):
                return False

            char = board[r][c]
            board[r][c] = "#"
            
            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                if dfs(r_new, c_new, i + 1):
                    return True
            
            board[r][c] = char
            return False
            
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        
        return False