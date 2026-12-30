class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # XOR(nums) ^ XOR(0..n) = missing
        res = len(nums)
        for i, num in enumerate(nums):
            res ^= i ^ num
        return res
        
        