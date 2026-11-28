class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visit = set()
        cou = { i:[] for i in range(numCourses)}

        for crs,pre in prerequisites:
            cou[crs].append(pre) 
        
        def dfs(crs):
            if crs in visit:
                return False
            
            if cou[crs] == []:
                return True
            visit.add(crs)

            for pre in cou[crs]:
                if dfs(pre) == False:
                    return False
                
            visit.remove(crs)
            cou[crs]=[]
            return True
        for i in range(numCourses):
            if dfs(i) == False:
                return False
        return True

