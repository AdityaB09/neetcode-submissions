class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj={i:[] for i in range(numCourses)}
        for i,j in prerequisites:
            adj[i].append(j)
        visit = set()
        def dfs(i):
            if i in visit:
                return False
            
            if adj[i] == []:
                return True
            visit.add(i)
            for j in adj[i]:
                if not dfs(j):
                    return False
            visit.remove(i)
            adj[i]=[]
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True