class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = 0
        res1 = nums[0]
        for n in nums:
            if res < 0:
                res = 0
            res+=n
            res1 = max(res,res1)
        return res1
        