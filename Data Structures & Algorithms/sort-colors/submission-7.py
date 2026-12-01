class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """


        def color_orderer(n, start):
            left, right = start, start
            while left < len(nums):
                if nums[left] != n:
                    right = max(right, left + 1)
                    while right < len(nums) and nums[right] != n:
                        right += 1
                    if right == len(nums):
                        return left
                    nums[left], nums[right] = nums[right], nums[left]
                left += 1

            return left
        
        last_red = color_orderer(0, 0)
        if last_red:
            last_white = color_orderer(1, last_red)
        else:
            last_white = color_orderer(1, 0)
        


            

        