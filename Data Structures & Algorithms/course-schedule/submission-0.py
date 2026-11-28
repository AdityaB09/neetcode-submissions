class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = { i: [] for i in range(numCourses)}
        visit = set()
        for i,n in prerequisites:
            preMap[i].append(n)

        def dfs(crs):

            if crs in visit:
                return False
            
            visit.add(crs)

            for i in preMap[crs]:
                if dfs(i)==False:
                    return False
            
            visit.remove(crs)
            return True


        
        for i in range(numCourses):
            if dfs(i) == False:
                return False
        return True