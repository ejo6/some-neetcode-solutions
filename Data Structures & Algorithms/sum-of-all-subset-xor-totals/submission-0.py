class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # Not a "substring", so we genuinely need to compute a lot

        total = 0

        def backtrack(i: int, curr: int) -> int:
            nonlocal total

            # Base case 1 (OOB):
            if i >= len(nums):
                total += curr
                return

            # Case 1: Include index in XOR
            curr = curr ^ nums[i]
            backtrack(i + 1, curr)

            # Case 2: Don't do that
            curr = curr ^ nums[i] # reverts XOR!
            backtrack(i + 1, curr)
        
        backtrack(0, total)
        return total
        


            