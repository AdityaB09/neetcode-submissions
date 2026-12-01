class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l = 0
        r = len(nums)-1
        res = []
        for i,a in enumerate(nums):
            if a>0:
                break
            if i>0  and nums[i]==nums[i-1]:
                continue
            l = i + 1
            r = len(nums)-1
            while l<r:
                three = nums[l]+nums[i]+ nums[r]

                if three > 0:
                    r-=1
                elif three < 0:
                    l+=1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1

                    while l<r and nums[l]==nums[l-1]:
                        l+=1
        return res
            
                

