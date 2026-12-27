class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res,part =[],[]
        def dfs(i,total,part):
            if total == target:
                res.append(part.copy())
                return
            if target < total or i >= len(nums):
                return 
            part.append(nums[i])

            dfs(i, nums[i]+total, part)

            part.pop()
            dfs(i+1,total, part)
        dfs(0,0,[])
        return res
        