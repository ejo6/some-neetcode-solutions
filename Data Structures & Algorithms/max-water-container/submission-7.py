class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # vol = min(heights[l], heights[r]) * (r - l)
        # Track the best so far, but move choose to move l/r greedily?

        l, r = 0, len(heights) - 1
        best = 0

        while l < r:
            vol = min(heights[l], heights[r]) * (r - l)
            best = max(best, vol)
            
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return best

