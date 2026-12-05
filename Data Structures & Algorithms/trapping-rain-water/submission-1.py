class Solution:
    def trap(self, height: List[int]) -> int:

        # Solve for maxLeft:
        maxLeft  = [0] * len(height)
        tallest = height[0]
        
        for i in range(1,len(height)):
            maxLeft[i] = tallest
            tallest = max(height[i], tallest) 

        # Solve for maxRight:
        maxRight = [0] * len(height)
        tallest = height[-1]
        
        for i in range(len(height) - 2, -1, -1):
            maxRight[i] = tallest
            tallest = max(height[i], tallest) 

        total = 0
        for i in range(len(height)):
            total += max(0, min(maxLeft[i], maxRight[i]) - height[i])

        return total

        # Algorithm:
        #   maxLeft := array where maxLeft[i] is the tallest block to the left
        #   maxRight := array where maxRight[i] is the tallest block to the right
        #       -> we could merge these later
        #   
        #   depth := array to track depth, [0] * len(heights)
        #   for i in range(len(heights)):
        #       depth[i] = ReLU(min(max(height[i + 1:]), max(height[:i])) - height[i]))
        #   
        #   return depth.sum()

        # Complexity:
        #   n = height.length
        #   Time: O(n), (3 passthroughts over n size lists)
        #   Space: O(n), (2 * n size auxillary lists)
    
        # Algorithm find_maxLeft:
        #   tallest = height[0]
        #   maxLeft = [0] * len(height)
        #   
        #   for i in range(1:len(height)):
        #       maxLeft[i] = tallest
        #       tallest = max(height[i], tallest) 

        # Algorithm find_maxRight:
        #   tallest = height[-1]
        #   maxRight = [0] * len(height)
        #   
        #   for i in range(len(height) - 2, -1, -1):
        #       maxRight[i] = tallest
        #       tallest = max(height[i], tallest) 

        # Key points:
        #   at index i: depth[i] = ReLU(min(max(height[i + 1:]), max(height[:i])) - height[i]))
        #       -> so the smaller of the two largest points on either side
        #       -> need to always know what the largest to each size is (monotonic stack) + dp array
        #           -> no need for monotnic stack here
        #       -> ReLU is max(0, val)


