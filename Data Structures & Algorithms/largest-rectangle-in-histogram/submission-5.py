class Solution:
    def largestRectangleArea(self, hei: List[int]) -> int:

        stack = []
        area = 0
        start = 0
        for i, h in enumerate(hei):
            start = i
            while stack and stack[-1][1]> h:
                ind,heiMax = stack.pop()
                area = max(area, (i-ind)*heiMax)
                start = ind
            stack.append([start,h])
        for i,h in stack:
            area = max(area,(len(hei)-i)*h)
        return area
