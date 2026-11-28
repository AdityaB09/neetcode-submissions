class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums)+1)]
        count  = {}
        res = []
        for i,n in enumerate(nums):
            count[n]=1+ count.get(n,0)
        
        for i,n in count.items():
            freq[n].append(i)

        for i in range(len(freq)-1,-1,-1):
            for j in freq[i]:
                res.append(j)
                if len(res)==k:
                    return res
                    
        
        

        