class Solution:
    def trap(self, height: List[int]) -> int:
        # Proper O(1) space:
        l, r = 0, len(height) - 1
        maxLeft, maxRight = height[l], height[r]
        total = 0

        while l < r:
            if maxLeft <= maxRight:
                l += 1
                maxLeft = max(maxLeft, height[l])
                total += maxLeft - height[l]
            else:
                r -= 1
                maxRight = max(maxRight, height[r])
                total += maxRight - height[r]
        return total

        
        # Algorithm O(1) space:
        #   track the tallest block seen to the left and right, that is the bottleneck:
        #   while l < r:
        #       if maxLeft is smaller (or tied):
        #           incrament left, maxLeft = max(maxLeft, height[l])
        #           total += maxLeft - height[l]
        #       else:
        #           decrament right, maxRight = max(maxRight, height[r])
        #           total += maxRight - height[r]


        # Algorithm O(n) space:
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
    
        # Key points:
        #   at index i: depth[i] = ReLU(min(max(height[i + 1:]), max(height[:i])) - height[i]))
        #       -> so the smaller of the two largest points on either side
        #       -> need to always know what the largest to each size is (monotonic stack) + dp array
        #           -> no need for monotnic stack here
        #       -> ReLU is max(0, val)


        # O(n) space solution
        # # Solve for maxLeft:
        # maxLeft  = [0] * len(height)
        # tallest = height[0]
        
        # for i in range(1,len(height)):
        #     maxLeft[i] = tallest
        #     tallest = max(height[i], tallest) 

        # # Solve for maxRight:
        # maxRight = [0] * len(height)
        # tallest = height[-1]
        
        # for i in range(len(height) - 2, -1, -1):
        #     maxRight[i] = tallest
        #     tallest = max(height[i], tallest) 

        # total = 0
        # for i in range(len(height)):
        #     total += max(0, min(maxLeft[i], maxRight[i]) - height[i])

        # return total

