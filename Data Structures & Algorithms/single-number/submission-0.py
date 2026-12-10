class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for n in nums:
            # Use bitwise XOR
            res ^= n
        return res