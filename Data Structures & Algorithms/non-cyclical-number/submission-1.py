class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n and n not in visit:
            if n==1:
                return True
            
            visit.add(n)
            n=self.helper(n)
            
        return False


    def helper(self,n):
        unit,digit,res=0,0,0
        while n:
            unit = n%10
            digit = unit**2
            res+=digit
            n = n//10
        return res