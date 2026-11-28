class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums==[]:
            return 0
        long = 1
        numset = set(nums)
        for i,n in enumerate(nums):
            if (n-1) not in numset:
               length = 1
               while (n+length) in numset:
                length +=1
                long = max(long,length)
            numset.add(n)
        
        return long