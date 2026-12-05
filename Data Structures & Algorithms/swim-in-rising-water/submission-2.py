class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        minH = [[grid[0][0],0,0]]
        heapq.heapify(minH)
        visit=set()
        visit.add((0,0))
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        while minH:
            t,r,c = heapq.heappop(minH)

            if r == (len(grid))-1 and c == len(grid) -1:
                return t
            
            for dr,dc in directions:
                neR,neC = r+dr,c+dc
                if (neR < 0  or neC < 0 or neR >= len(grid) or neC >= len(grid) or (neR,neC) in visit):
                    continue
                visit.add((neR,neC))
                heapq.heappush(minH, [max(t,grid[neR][neC]),neR,neC])
        return t
