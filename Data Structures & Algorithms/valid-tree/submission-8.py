class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
            adj = {i:[] for i in range(n)}

            for i,j in edges:
                adj[i].append(j)
                adj[j].append(i)
            output = []
            visit = set()
            cycle = set()
            def dfs(i,prev):
                if i in cycle:
                    return False
                
                cycle.add(i)
                for j in adj[i]:
                    if  j == prev:
                        continue
                    if dfs(j,i)==False:
                        return False
                return True
            
           
            return dfs(0,-1) and len(cycle)==n
        