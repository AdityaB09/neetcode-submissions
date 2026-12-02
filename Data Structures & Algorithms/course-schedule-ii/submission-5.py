class Solution:
    def findOrder(self, nc: int, prereq: List[List[int]]) -> List[int]:
            adj = {i:[] for i in range(nc)}

            for i,j in prereq:
                adj[i].append(j)
            output = []
            visit = set()
            cycle = set()
            def dfs(i):
                if i in cycle:
                    return False
                if i in visit:
                    return True
                cycle.add(i)
                for j in adj[i]:
                    if dfs(j)==False:
                        return False
                
                cycle.remove(i)
                visit.add(i)
                output.append(i)
                return True
            
            for i in range(nc):
                if not dfs(i):
                    return []
            return output
        