class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r  = k = max(piles)
        l = 1

        while l<=r:
            mid = (l+r)//2
            total = 0
            for p in piles:
                total+=math.ceil(float(p)/mid)
            
            if total > h:
                    l = mid+1
            else:
                    k = min(mid,k)
                    r = mid-1
        return k 
            
