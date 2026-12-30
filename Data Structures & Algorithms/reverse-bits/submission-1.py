class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            # Basically keep pushing the least significant bit back
            # then append the next lowest bit of n (original number)
            # voodoo magic
            res = (res << 1) | ((n >> i) & 1)

        return res

        # def getBitAt(val: int, i: int) -> int:
        #     # put our index to the front, and get rid of everything else with AND
        #     return (val >> i) & 1

        # def setBitAt(val: int, setTo: int, i: int) -> None:
        #     # put get the bit to the right index (followed by zeros) then OR
        #     return val | (setTo << i)

        # res = 0
        # for i in range(32):
        #     res = setBitAt(res, getBitAt(n, (i)), 31 - i)
        
        # return res
                
