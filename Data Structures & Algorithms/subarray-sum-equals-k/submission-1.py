class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        l, r = 0, 1
        total = 0
        while l < len(nums):
            cur_sum = nums[l]
            if cur_sum == k:
                total += 1
            while r < len(nums):
                cur_sum += nums[r]
                if cur_sum == k:
                    total += 1
                    print(l, r)
                r += 1

            cur_sum = 0
            l += 1
            r = l + 1

        
        return total