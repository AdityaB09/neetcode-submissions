class Solution:
    def longestPalindrome(self, s: str) -> str:
        l = 0
        r = len(s)-1
        output = ""
        resLen = 0
        maxR = 0
        for i in range(len(s)):
            l,r=i,i

            while l<=r and l > -1 and r <= len(s)-1 and s[l]==s[r]:
                resLen = (r-l+1)
                if resLen > maxR:
                    output = s[l:r+1]
                    maxR = max(maxR,resLen)
                l-=1
                r+=1
            
            l,r=i,i+1

            while l<=r and l > -1 and r <= len(s)-1 and s[l]==s[r]:
                resLen = (r-l+1)
                if resLen > maxR:
                    output = s[l:r+1]
                    maxR = max(maxR,resLen)
                l-=1
                r+=1
        return output
                                

