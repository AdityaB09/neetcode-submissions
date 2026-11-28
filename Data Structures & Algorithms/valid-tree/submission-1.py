class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #preMap = { i:[] for i in range(n)}
        if len(edges) != n - 1:
            return False
        neigh= [[] for _ in range(n)]
        for i,a in (edges):
            neigh[i].append(a)
            neigh[a].append(i)
        visit = set()
        def dfs(e,act):
            if e in visit:
                return False
            
            visit.add(e)
            for i in neigh[e]:
                if i == act:
                    continue
                if dfs(i,e)==False:
                    return False
            
            
            return True
        
        # for i in range(n):
        #     if dfs(i)==False:
        #         return False
        return dfs(0,-1) and len(visit) == n