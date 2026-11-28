class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        visit = set()
        dist = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    visit.add((r,c))
                    q.append([r,c])


        def addRoom(r,c):
            if (r<0 or c < 0 or rows == r or cols == c or grid[r][c] == -1 or (r,c) in visit):
                return 
            visit.add((r,c))
            q.append([r,c])
           
          
        while q:
               for i in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = dist
                addRoom(r+1,c)
                addRoom(r-1,c)
                addRoom(r,c+1)
                addRoom(r,c-1)
               dist+=1
            

                

                    



        