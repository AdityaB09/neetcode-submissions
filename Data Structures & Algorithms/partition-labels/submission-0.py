class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastInd = {}
        end = 0
        output = []
        prevEnd = -1
        for i,c in enumerate(s):
            lastInd[c] = i 

        for i in range(len(s)):
            end = max(end,lastInd[s[i]])
            if i == end:
                output.append(i-prevEnd)
                prevEnd = i
        
        return output