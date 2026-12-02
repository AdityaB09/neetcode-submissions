# class Solution:
#     def permute(self, nums: List[int]) -> List[List[int]]:

#         if len(nums)==0:
#             return [[]]

#         perms = self.permute(nums[1:])
#         res = []
#         for p in perms:
#             for i in range(len(p)+1):
#                 p_copy = p.copy()
#                 p_copy.insert(i,nums[0])
#                 res.append(p_copy)
#         return res

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        self.backtrack(nums, 0)
        return self.res

    def backtrack(self, nums: List[int], idx: int):
        if idx == len(nums):
            self.res.append(nums.copy())
            return
        for i in range(idx, len(nums)):
            nums[idx], nums[i] = nums[i], nums[idx]
            self.backtrack(nums, idx + 1)
            nums[idx], nums[i] = nums[i], nums[idx]