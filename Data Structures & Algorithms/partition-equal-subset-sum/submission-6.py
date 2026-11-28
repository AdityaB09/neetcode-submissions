class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        temp = set()
        dp = set()
        dp.add(0)
        if (sum(nums)%2):
            return False

        for i in range(len(nums)-1,-1,-1):
            temp = set()
            for j in dp:
                temp.add(nums[i]+j)
                temp.add(j)

                if (sum(nums) // 2) in dp:
                    return True
            dp = temp
            
        return True if (sum(nums)//2) in dp else False
        