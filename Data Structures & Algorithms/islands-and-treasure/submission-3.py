class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
     
        visit = set()
        def dfs(r,c):
            if ( r<0 or c<0 or r>=len(grid) or c>=len(grid[0]) or grid[r][c]!=2147483647 or (r,c) in visit):
                return 
            visit.add((r,c))
            q.append([r,c])

            return 

        
        q=deque()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]==0:
                    visit.add((r,c))
                    q.append([r,c])
        dist = 0
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                grid[r][c]= dist
                dfs(r+1,c)
                dfs(r-1,c)
                dfs(r,c+1)
                dfs(r,c-1)
            dist+=1
        