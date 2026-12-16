class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        stack = []

        for i,h in enumerate(heights):
            while stack and stack[-1][1]<=h:
                stack.pop()
            stack.append([i,h])
        res = []
        for i,h in stack:
            res.append(i)
        return res


        