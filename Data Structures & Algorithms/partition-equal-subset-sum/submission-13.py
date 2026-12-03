class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2:
            return False
        target  = sum(nums)/ 2
        dp = set()
        dp.add(0)

        for n in nums:
            newDP = set()
            for t in dp:
                
                newDP.add(t+n)
                newDP.add(t)
            
            dp = newDP
            if target in dp:
                    return True
        return False 
