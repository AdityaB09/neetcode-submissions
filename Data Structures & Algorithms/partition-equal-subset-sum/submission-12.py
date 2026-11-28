class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        dp = set()
        if sum(nums)%2:
            return False
        target = sum(nums)//2
        dp.add(0)
        for i in range(len(nums)):
            nextDP = set()

            for t in dp:
                if target == t:
                    return True
                nextDP.add(t+nums[i])
                nextDP.add(t)
            dp = nextDP
        
        return target == t