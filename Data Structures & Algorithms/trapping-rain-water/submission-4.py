class Solution:
    def trap(self, height: List[int]) -> int:

        wat = 0
        l = 0
        r = len(height) - 1
        maxHl, maxrl = height[l],height[r]
        while l<r:
            if maxHl < maxrl:
                l+=1

                maxHl = max(maxHl,height[l])

                wat+=maxHl - height[l]

            else:
                r-=1
                maxrl = max(maxrl,height[r])

                wat+= maxrl - height[r]
        return wat
            
        