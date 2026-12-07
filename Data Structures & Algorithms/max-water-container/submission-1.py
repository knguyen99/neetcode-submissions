class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        lptr = 0
        rptr = len(heights) - 1
        
        while lptr < rptr:
            ans = max(ans, min(heights[lptr], heights[rptr]) * (rptr - lptr))
            if heights[lptr] < heights[rptr]:
                lptr += 1
            else:
                rptr -= 1
        return ans