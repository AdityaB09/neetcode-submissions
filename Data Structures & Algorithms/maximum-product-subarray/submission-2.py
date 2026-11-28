class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMax = 1
        curMin = 1
        res = max(nums)
        for n in nums:
            if n==0:
                curMax = 1
                curMin = 1
                continue
            tmp = n*curMax
            curMax = max(n,n*curMin,n*curMax)

            curMin = min(n,n*curMin,tmp)
            res = max(res,curMax)
        
        return res