class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA = 0
        l, r = 0, len(heights) - 1
        while l < r:
            lh, rh = heights[l], heights[r]
            length = r - l
            height = min(lh, rh)
            area = length * height
            maxA = max(area, maxA)
            if lh < rh:
                l += 1
            else:
                r -= 1
        return maxA