class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxF = 0
        count = {}
        reslen = 0
        l = 0
        for r in range(len(s)):
            count[s[r]] = 1+ count.get(s[r],0)
            maxF = max(count[s[r]],maxF)

            if ((r-l+1)) - max(count.values()) > k:
                count[s[l]]-=1
                l+=1  
            reslen = max((r-l+1),reslen)
        return reslen