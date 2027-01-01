class Solution:
    def countSubstrings(self, s: str) -> str:
        res = 0
        resLen = 0
        for i in range(len(s)): 
            l = i
            r = i
            while l>= 0  and r < len(s) and s[l]==s[r]:
                # if resLen < (r-l+1):
                #     resLen = (r-l+1)
                res+=1
                l-=1
                r+=1


            l = i
            r = i+1
            while l >= 0  and r < len(s) and s[l]==s[r]:
                # if resLen < (r-l+1):
                #     resLen = (r-l+1)
                res +=1
                l-=1
                r+=1
        return res