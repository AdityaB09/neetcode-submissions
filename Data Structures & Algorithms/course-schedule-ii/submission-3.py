class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        visit = set()
        cou = { i:[] for i in range(numCourses)}
        output = []
        cycle = set()
        for crs,pre in prerequisites:
            cou[crs].append(pre) 
        
        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visit:
                return True
            
            
            cycle.add(crs)

            for pre in cou[crs]:
                if dfs(pre) == False:
                    return False
            cycle.remove(crs)
            visit.add(crs)
            output.append(crs)
            return True

        for i in range(numCourses):
            if dfs(i) == False:
                return []
        return output

