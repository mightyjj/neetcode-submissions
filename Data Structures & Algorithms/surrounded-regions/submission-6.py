class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

        def flip(r, c):
            board[r][c] = "T"
            queue = collections.deque()
            queue.append((r, c))

            while queue:
                r, c = queue.popleft()
                for r_dir, c_dir in directions:
                    r_new, c_new = r + r_dir, c + c_dir

                    if (0 <= r_new < ROWS and
                        0 <= c_new < COLS and
                        board[r_new][c_new] == "O"):
                        board[r_new][c_new] = "T"
                        queue.append((r_new, c_new))

        for i in range(COLS):
            if board[0][i] == "O":
                flip(0, i)
            
            if board[ROWS - 1][i] == "O":
                flip(ROWS - 1, i)
        
        for i in range(ROWS):
            if board[i][0] == "O":
                flip(i, 0)
            
            if board[i][COLS - 1] == "O":
                flip(i, COLS - 1)


        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                    
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "T":
                    board[r][c] = "O"

        
        