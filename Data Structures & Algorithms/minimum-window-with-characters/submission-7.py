class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        countT = {

        }
        window = {}
        have = 0
        for c in t:
            countT[c] = 1 + countT.get(c,0)
        l = 0
        reslen = float("inf")
        resp = [0,0]
        need = len(countT)
        for r in range(len(s)):
            c = s[r]
            window[c] =  1 + window.get(c,0)
            if c in countT and window[c]==countT[c]:
                have+=1
            
            while have==need:
                if ((r-l+1)<reslen):
                    reslen = (r-l+1)
                    resp = [l,r]
                window[s[l]]-=1
                if s[l] in countT and window[s[l]]<countT[s[l]]:
                            have-=1
                l+=1
        l,r = resp
        return s[l:r+1] if reslen != float('inf') else ""
            