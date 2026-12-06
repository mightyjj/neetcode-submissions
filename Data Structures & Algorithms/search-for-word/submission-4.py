class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        visited = set()

        def dfs(r, c, i):
            if i == len(word) - 1:
                return True
            
            visited.add((r, c))

            for r_dir, c_dir in directions:
                r_new, c_new = r + r_dir, c + c_dir

                if (0 <= r_new < ROWS and
                    0 <= c_new < COLS and
                    board[r_new][c_new] == word[i + 1] and
                    (r_new, c_new) not in visited):

                    if dfs(r_new, c_new, i + 1):
                        return True
            
            visited.remove((r, c))

            return False

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        
        return False