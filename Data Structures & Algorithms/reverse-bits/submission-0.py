class Solution:
    def reverseBits(self, n: int) -> int:
        def getBitAt(val: int, i: int) -> int:
            return (val >> i) & 1

        def setBitAt(val: int, setTo: int, i: int) -> None:
            return val | (setTo << i)

        res = 0
        for i in range(32):
            res = setBitAt(res, getBitAt(n, (i)), 31 - i)
        
        return res
                
