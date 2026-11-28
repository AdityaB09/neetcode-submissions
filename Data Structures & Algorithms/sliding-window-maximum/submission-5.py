class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        resArr = []
        maxv = -99999999
        l=0
        r=k-1

       
        while r!= len(nums):
            maxv=nums[l]
            for i in range(l,r+1):
                
                maxv = max(maxv, nums[i])
            resArr.append([nums[l:r+1]])
            res.append(maxv)
            l+=1
            r+=1
        print(resArr)
        return res
