class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visit = set()
        preMap = { i:[] for i in range(n)}
        output = []
        for crs,pre in edges:
            preMap[crs].append(pre)
            preMap[pre].append(crs)
        
        def dfs(crs,prev):
            if crs in visit:
                return False
            visit.add(crs)
            for pre in preMap[crs]:
               if pre == prev:
                continue
               if dfs(pre,crs) ==  False:
                return False
            visit.add(crs)
            
            return True
        
            
        return dfs(0,-1) and n == len(visit)

        