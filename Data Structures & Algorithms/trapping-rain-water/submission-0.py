class Solution:
    def trap(self, height: List[int]) -> int:

        if not height: return 0

        water = 0
        L,R = 0, len(height) - 1
        maxL = height[L]
        maxR = height[R]

        while L < R:
            if maxL < maxR:
                L += 1
                maxL = max(maxL,height[L])
                water += maxL - height[L]
            else:
                R -=1
                maxR = max(maxR,height[R])
                water += maxR - height[R]

        return water
