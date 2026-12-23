class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(nums1) > len(nums2):
            A, B = B, A

        total = len(nums1) + len(nums2)
        half = total // 2

        l, r = 0, len(A) - 1
        while True:
            m1 = (l + r) // 2
            m2 = half - m1 - 2

            Aleft = A[m1] if m1 >= 0 else float("-infinity")
            Aright = A[m1 + 1] if m1 + 1 <= len(A) - 1 else float("infinity")
            Bleft = B[m2] if m2 >= 0 else float("-infinity")
            Bright = B[m2 + 1] if m2 + 1 <= len(B) - 1 else float("infinity")

            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 0:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
                return min(Aright, Bright)
            elif Aleft > Bright:
                r = m1 - 1
            else:
                l = m1 + 1