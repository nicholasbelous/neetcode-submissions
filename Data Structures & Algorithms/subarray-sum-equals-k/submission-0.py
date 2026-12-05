class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        l, r = 0, 0
        total = 0
        while l <= len(nums):
            while r <= len(nums):
                tot = sum(nums[l:r])
                if tot == k:
                    total += 1
                r += 1

            l += 1
            r = l

        
        return total