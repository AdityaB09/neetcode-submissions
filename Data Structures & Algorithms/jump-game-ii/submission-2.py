class Solution:
    def jump(self, nums: List[int]) -> int:
        counter = 0
        r=0
        l=0
        while r < len(nums)-1:
            farthest = 0
            for r in range(l,r+1):
                farthest = max(farthest,r+nums[r])
            l = r+1
            r = farthest
            counter +=1
        return counter
        