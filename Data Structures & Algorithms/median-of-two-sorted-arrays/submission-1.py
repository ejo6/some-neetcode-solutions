class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        p1, p2 = nums1, nums2
        total = len(nums1) + len(nums2)
        mIndex = total // 2 # the median idex if we did merge (or (m[mIndex] + m[mIndex]) / 2)

        if len(nums1) > len(nums2):
            p1, p2 = p2, p1

        l, r = 0, len(p1) - 1

        # Gaurenteed a median so keep running until we find one
        while True:
            i = (l + r) // 2 # p1
            j = mIndex - i - 2

            p1Left = p1[i] if i >= 0 else float('-inf')
            p1Right = p1[i + 1] if i + 1 < len(p1) else float('inf')

            p2Left = p2[j] if j >= 0 else float('-inf')
            p2Right = p2[j + 1] if j + 1 < len(p2) else float('inf')

            # Valid partitioning
            if p1Left <= p2Right and p2Left <= p1Right:
                # Odd:
                if total % 2 == 1:
                    return min(p1Right, p2Right)
                # Even:
                else:
                    return (max(p1Left, p2Left) + min(p1Right, p2Right)) / 2
            elif p1Left > p2Right:
                r = i - 1
            else:
                l = i + 1
            

