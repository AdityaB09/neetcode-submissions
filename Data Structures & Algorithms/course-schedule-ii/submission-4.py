class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj={i:[] for i in range(numCourses)}
        for i,j in prerequisites:
            adj[i].append(j)
        visit = set()
        output = []
        cycle = set()
        def dfs(i):
            if i in visit:
                return False
            if i in cycle:
                return True
            # if adj[i] == []:
            #     return True
            visit.add(i)
            for j in adj[i]:
                if not dfs(j):
                    return False
            visit.remove(i)
            cycle.add(i)
            output.append(i)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return output