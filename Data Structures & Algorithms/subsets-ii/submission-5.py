class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res,part =[],[]
        nums.sort()
        def dfs(i,part):
            if i == len(nums):
                res.append(part.copy())
                return
            # if target < total or i >= len(nums):
            #     return 
            part.append(nums[i])

            dfs(i+1, part)

            part.pop()
            while i+1 < len(nums) and nums[i+1]==nums[i]:
                i=i+1
            dfs(i+1, part)
        dfs(0,[])
        return res