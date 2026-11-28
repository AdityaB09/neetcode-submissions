class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visit=set()
        q=deque()
        fresh=0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    fresh+=1
                if grid[r][c]==2:
                    q.append([r,c])
                    visit.add((r,c))
        t=0
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        while q and fresh>0:
            for i in range(len(q)):
                row,col = q.popleft()
            
                for dr,dc in directions:
                    r = row+dr
                    c = col+dc

                    if (r>=rows or c>=cols or r<0 or c < 0 or r < 0 or
                    (r,c) in visit or grid[r][c]!=1):
                        continue
                    grid[r][c]=2
                    visit.add((r,c))
                    q.append([r,c])
                    fresh-=1
            t+=1
        return t if fresh==0 else -1

