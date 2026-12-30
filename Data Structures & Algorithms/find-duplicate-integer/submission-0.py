class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Imagine a linked list, each node of value i pointing to nums[i]
        # Since we're 1..n we can cycle through indecies until we meet
        # A meeting is gauranteed 


        slow = 0
        fast = 0
        # Okay since we always have a duplicate
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]
        
        return slow
        
