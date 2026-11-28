class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        par = [ i for i in range(n)]
        rank = [1] * n

        def find(n):
            res = par[n]

            while res != par[n]:
                par[n] = par[par[n]]
                res = par[n]
            return res


        def unionfind(n1,n2):
            p1,p2 = find(n1),find(n2)

            if p1==p2:
                return False
            
            if rank[p2] > rank[p1]:
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            return True
        res = n
        for n1,n2 in edges:
            res -= unionfind(n1,n2) 
        return res
