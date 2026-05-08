class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # volume = distance * min(heights[lo], heights[hi])
        maxVolume = 0
        lo = 0
        hi = len(heights) - 1
        while lo < hi:
            volume = (hi - lo) * min(heights[lo], heights[hi])
            maxVolume = max(volume, maxVolume)
            if heights[lo] < heights[hi]:
                lo += 1
            else:
                hi -= 1
        return maxVolume