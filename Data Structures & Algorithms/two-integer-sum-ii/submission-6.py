class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = 0
        r = len(nums) - 1

        while l < r:
            k =  nums[l]+nums[r]
            if target < k:
                r-=1
            elif target > k:
                l+=1
            else:
                return [l+1,r+1]
        return []