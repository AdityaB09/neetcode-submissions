class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        visit = set()
        "O->T"

        def dfs(r,c):
            if (r>= rows or c >=cols or r <0 or c<0 or (r,c) in visit
            or board[r][c]!='O' or board[r][c]=='X'):
                return

            visit.add((r,c))
            board[r][c] = "T"

            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

            return


        
        for r in range(rows):
            for c in range(cols):
                if board[r][c]=="O" and (r in [0,rows - 1] or c in[0,cols-1]):
                    dfs(r,c)
        "O->X"
        for r in range(rows):
            for c in range(cols):
                if board[r][c]=='O':
                    board[r][c]="X"
        "T->O"
        for r in range(rows):
            for c in range(cols):
                if board[r][c]=='T':
                    board[r][c]="O"
