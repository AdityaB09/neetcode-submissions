class Solution:
    def canFinish(self, nc: int, prereq: List[List[int]]) -> bool:
            adj = {i:[] for i in range(nc)}

            for i,j in prereq:
                adj[i].append(j)
            visit = set()
            comp = set()
            def dfs(i):
                if i in visit:
                    return False
                if i in comp:
                    return True
                visit.add(i)
                for j in adj[i]:
                    if dfs(j)==False:
                        return False
                
                visit.remove(i)
                comp.add(i)
                return True
            
            for i in range(nc):
                if not dfs(i):
                    return False
            return True
        