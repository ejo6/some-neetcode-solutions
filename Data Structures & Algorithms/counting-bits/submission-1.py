class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] # result array + dp in-one
        K = 10   # 2^10 = 1024 > 1000 (constraint)

        for k in range(K):
            for i in range(2 ** k, 2 ** (k + 1)):
                if i > n: return dp
                dp.append(1 + dp[i - (2 ** k)])
        # print(dp)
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
        #       ->