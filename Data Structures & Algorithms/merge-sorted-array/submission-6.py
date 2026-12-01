class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        dif = len(nums1) - len(nums2)
        n1 = 0
        n2 = 0

        if n == 0 :
            return 

        while n1 < dif:
            if nums1[n1] > nums2[n2]:
                start = n1
                while n1 < dif and n2 < len(nums2) and nums1[n1] > nums2[n2]:
                    nums1[n1], nums2[n2] = nums2[n2], nums1[n1]
                    n1 += 1
                    n2 += 1
                n1 = start + 1
                n2 = 0
                if sum(nums2) == 0:
                    return
            else:
                n1 += 1
        
        n1 = dif
        n2 = nums2.index(min(nums2))
        print(nums1)
        print(nums2)
        print(n1)
        print(n2)
        for _ in range(len(nums1) - dif):
            if n2 == len(nums2) :
                n2 = 0
            nums1[n1], nums2[n2] = nums2[n2], nums1[n1]
            n1 += 1
            n2 += 1

        # print(n1)
        # print(n2)
        # print(dif)

        return