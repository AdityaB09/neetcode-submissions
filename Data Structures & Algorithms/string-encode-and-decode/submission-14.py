class Solution:

    def encode(self, strs: List[str]) -> str:

        res = ""

        for s in strs:
            res = res + str(len(s)) + "#" + s
        return res
     
    def decode(self, strs) :
       i = 0
       j = 0
       res = []
       while i < len(strs):
        j = i 
        while strs[j] != "#":
            j+=1
        leng = int((strs[i:j]))
        res.append(strs[j+1:j+leng+1])

        i = j + leng + 1  
       return res 

             
    
