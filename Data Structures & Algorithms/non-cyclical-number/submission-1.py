class Solution:
    def isHappy(self, n: int) -> bool:
        # Better question is, is this a deciable problem?
        #   -> Yes, proven by Arthur Porges in 1945

        # Using floyds cycle detection we can do this faster (1 and 2 steps):
        def step(x: int) -> int:
            total = 0
            while x:
                x, d = divmod(x, 10)
                total += d * d
            return total

        slow, fast = n, step(n)
        while fast != 1 and slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        return fast == 1
