class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        res = [0]*len(temp)
        stack = [] #index,temp

        for i,t in enumerate(temp):
            while stack and stack[-1][1] < t:
               ind,Temp =stack[-1]
               res[ind]=(i-ind)
               stack.pop()

               
            stack.append([i,t])
        return res
