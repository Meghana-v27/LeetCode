class Solution:
    def trap(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        left_max,r_max=0,0
        water=0
        while l<r:
            if height[l]<height[r]:
                if height[l]>=left_max:
                    left_max=height[l]
                else:
                    water+=left_max-height[l]
                l+=1
            else:
                if height[r]>=r_max:
                    r_max=height[r]
                else:
                    water+=r_max-height[r]
                r-=1
        return water