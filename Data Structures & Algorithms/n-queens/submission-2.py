class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        posdiag = set()
        negdiag = set()
        board = [['.']*n for i in range(n)]
        res = []

        def dfs(r):
            if r == len(board):
                return res.append(["".join(row) for row in board])
            

            
            for c in range(n):
                if c in  cols or (r+c) in posdiag or (r-c) in negdiag:
                    continue

                cols.add(c)
                negdiag.add((r-c))
                posdiag.add((r+c))
                board[r][c] = 'Q'
                dfs(r+1)
                
                cols.remove(c)
                negdiag.remove((r-c))
                posdiag.remove((r+c))
                board[r][c] = '.'
            return res
        
        return dfs(0)


