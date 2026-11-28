class Solution:

    def encode(self, strs: List[str]) -> str:
       res = ""
       for st in strs:
        res+=str(len(st))+"#"+st
       return res


    def decode(self, s: str) -> List[str]:
        i = 0
        j = 0
        res = []
        alp = ""
        while (i < len(s)):
            j=i

            while (s[j]!="#"):
                j=j+1
            lenS = int(s[i:j])
            alp=str(s[j+1:j+1+lenS])
            res.append(alp)
            i = int (j + 1 + lenS)
        return res

