class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        n1 = 0
        n2 = 0

        if m == 0 and n == 0:
            return 

        while n1 < len(nums1) and n2 < len(nums2):
            if nums1[n1] > nums2[n2] or nums1[n1] == 0:
                start = n1
                while n1 < len(nums1) and n2 < len(nums2) and (nums1[n1] > nums2[n2] or nums1[n1] == 0):
                    nums1[n1], nums2[n2] = nums2[n2], nums1[n1]
                    n1 += 1
                    n2 += 1
                n1 = start + 1
                n2 = 0
                if sum(nums2) == 0:
                    return
            else:
                n1 += 1

        print(nums1)
        print(nums2)

        return