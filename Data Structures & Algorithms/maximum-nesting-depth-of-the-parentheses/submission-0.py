class Solution:
    def maxDepth(self, s: str) -> int:
        count = 0
        cnt = 0
        for n in s:
            if n=="(":
                cnt+=1
            elif n==")":
                cnt-=1
            count = max(cnt,count)
        return count