class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        max_area=0
        r=len(height)-1
        while l<=r:
            width=r-l
            heigh=min(height[l],height[r])
            area=width*heigh
            max_area=max(area,max_area)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max_area