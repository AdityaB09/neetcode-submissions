class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
       
        adj = [[] for i in range(n) ]
        for n1,n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
       
        cycle = set()
        
        def dfs(crs,prev):
            if crs in cycle:
                return False
            
            
            
            cycle.add(crs)

            for j in adj[crs]:
                if j==prev:
                    continue
                if dfs(j,crs) == False:
                    return False

            
            return True

        
        return dfs(0,-1) and len(cycle)==n