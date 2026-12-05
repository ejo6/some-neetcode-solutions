class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        # Need to always know where the next lower price is
        # Use the stack to track the index of un-adjusted prices

        res = prices[:]
        s = []

        for i in range(len(prices)):
            while s and prices[s[-1]] >= prices[i]:
                j = s.pop()
                res[j] = prices[j] - prices[i]
            s.append(i)
        
        return res


