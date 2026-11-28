class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = [ [] for _ in range(len(nums)+1)]

        count = {}

        for i,n in enumerate(nums):
            count[n] = 1 + count.get(n,0)
        
        for i,n in count.items():
            freq[n].append(i)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        
        