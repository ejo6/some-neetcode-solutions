class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)  # result array + dp in-one
        K = 100             

        for k in range(K):
            p = 1 << k # = 2 ** k, way faster in python CPU
            for i in range(p, 2 * p):
                if i > n: return dp
                dp[i] = 1 + dp[i - p]
        return dp



        # Split by the MSB
        # 1, 2-3, 4-7, 8-15, 16-31
        # log_2: 0-1, 1-2, 2-3

        # 0000 - 0: base case

        # 0001 - 1: 1 + dp[0] 

        # 0010 - 1: 1 + dp[0] 
        # 0011 - 2: 1 + dp[1] 

        # 0100 - 1: 1 + dp[0]
        # 0101 - 2: 1 + dp[1]
        # 0110 - 2: 1 + dp[2]
        # 0111 - 3: 1 + dp[3]

        # 1000 - 1: 1 + dp[0]
        # 1001 - 2: 1 + dp[1]
        # 1010 - 2: 1 + dp[2]
        # 1011 - 3: 1 + dp[3]
        # 1100 - 2: 1 + dp[4]
        # 1101 - 3: 1 + dp[5]
        # 1110 - 3: 1 + dp[6]
        # 1111 - 4: 1 + dp[7]

        # Idea: use dp[] where dp[i] is the number of bits in i
        #       -> uses no uneseccary space, since we need to construct a return array anyways
