class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res,part =[],[]
        nums.sort()
        def dfs(i,total,part):
            if total == target:
                res.append(part.copy())
                return
            if target < total or i >= len(nums):
                return 
            part.append(nums[i])

            dfs(i+1, nums[i]+total, part)

            part.pop()
            while i+1 < len(nums) and nums[i+1]==nums[i]:
                i=i+1
            dfs(i+1,total, part)
        dfs(0,0,[])
        return res