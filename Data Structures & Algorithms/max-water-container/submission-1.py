class Solution:
    def maxArea(self, h: List[int]) -> int:
        l = 0
        r = len(h) - 1
        area,maxA = 0 , 0
        while l<r:
           
            area = (r-l)*min(h[l],h[r])
            maxA = max(area,maxA)
            if h[l]<h[r]:
                l+=1
            else:
                r-=1        
        return maxA