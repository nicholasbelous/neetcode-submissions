class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left, right = 0,0

        while right < len(nums) and left < len(nums):
            if nums[left] != 0:
                while right < len(nums) and nums[right] != 0:
                    right += 1
                if right == len(nums):
                    break
                nums[left], nums[right] = nums[right], nums[left]
            left += 1
                

            

        