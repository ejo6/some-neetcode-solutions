class Solution:
    def isHappy(self, n: int) -> bool:
        # Algorithm:
        #   while n != 1:
        #       n = split up n and compute the sum of squares
        #       if n == 1: return True
        #       else:
        #           hash the value and keep going until we see it or 1.

        # Better question is, is this a deciable problem?
        #   -> Yes, proven by Arthur Porges in 1945

        seen = set()

        while True:
            n = str(n)
            newN = 0
            for d in n: newN += int(d) ** 2
            if newN == 1: return True
            if newN in seen: return False
            seen.add(newN)
            n = newN
