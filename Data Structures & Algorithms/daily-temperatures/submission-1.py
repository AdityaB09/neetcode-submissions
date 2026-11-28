class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0]*len(temperatures)
        for i,n in enumerate(temperatures):
            while stack and stack[-1][1]<n:
                stackind,stackt = stack.pop()
                res[stackind]=(abs(stackind - i))
            stack.append([i,n])
        
        return res
        