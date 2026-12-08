class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # Kind of easy, just add and carry. Since we have an int,
        # going to do this super lazily by casting and adding.
        # This approach would break for many floating point representations 
        # numbers, but oh well :/

        # list[int] -> int
        # requires input validation but that is gaurenteed in constraints
        number = int("".join(map(str, digits)))
        number += 1

        return [int(d) for d in str(number)]

