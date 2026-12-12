class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res+= str(len(s))+"#"+str(s)
        return res

    def decode(self, s: str) -> List[str]:

        i,j=0,0
        res = ""
        resArr = []
        num=0
        while ( i < len(s)):

            j = i

            while s[j]!="#":
                j=j+1
            
            numLen=int(s[i:j])

            res = str(s[j+1:j+1+numLen])
            resArr.append(res)

            i = j + 1 + numLen
        

        return resArr    
