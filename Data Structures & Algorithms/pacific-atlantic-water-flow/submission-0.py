class Solution:
    def pacificAtlantic(self, h: List[List[int]]) -> List[List[int]]:
        rows = len(h)
        cols = len(h[0])
        pac,atl=set(),set()
        def dfs(r,c,visit,prev):
            if (r<0 or c<0 or r >=rows or c>=cols or (r,c) in visit or prev > h[r][c]):
                return 
            visit.add((r,c))

            dfs(r+1,c,visit,h[r][c])
            dfs(r-1,c,visit,h[r][c])
            dfs(r,c+1,visit,h[r][c])
            dfs(r,c-1,visit,h[r][c])
           
            return

        
        for c in range(cols):
           dfs(0,c,pac,h[0][c])
           dfs(rows-1,c,atl,h[rows-1][c])

        
        for r in range(rows):
           dfs(r,0,pac,h[r][0])
           dfs(r,cols-1,atl,h[r][cols-1])

        out = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) in pac and (r,c) in atl:
                    out.append([r,c])
        return out
