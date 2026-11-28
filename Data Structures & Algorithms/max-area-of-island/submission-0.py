class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        
        def dfs(r,c):
            if (r < 0 or r >= rows or c<0 or c>=cols or grid[r][c]==0):
                return 0
            
            grid[r][c]=0
            self.res = 0
            self.res+=dfs(r+1,c)
            self.res+=dfs(r-1,c)
            self.res+=dfs(r,c+1)
            self.res+=dfs(r,c-1)

            return 1 + self.res
        mArea = 0
        for r in range(rows):
            for c in range(cols):
            
                    mArea = max(mArea,dfs(r,c))
                

        return mArea