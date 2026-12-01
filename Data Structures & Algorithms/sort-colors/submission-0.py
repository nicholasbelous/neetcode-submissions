class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left, right = 0,0
        
        red = None
        white = None
        blue = None

        for n in range(len(nums)):
            if not red and nums[n] == 0:
                red = n
            if not white and nums[n] == 1:
                white = n
            if not blue and nums[n] == 2:
                blue = n

        while left < len(nums) and right < len(nums):
            if nums[left] == 0:
                left = 1

        