class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
          res += str(int(len(s))) + "#" + s
        return res


    def decode(self, str: str) -> List[str]:

        i,j = 0,0
        res = []

        while i < len(str):
            j = i

            while str[j]!= "#":
                j+=1
            length = int(str[i:j])
            res.append(str[j+1:j+1+length])

            i = j+1+length

        return res
            
            

