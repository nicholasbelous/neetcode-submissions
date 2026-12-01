class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """


        def color_orderer(n, start):
            left, right = start, start
            last_seen = None
            while right < len(nums) and left < len(nums):
                if nums[left] != n:
                    while right < len(nums) and nums[right] != 0:
                        right += 1
                    if right == len(nums):
                        last_seen = left
                        break
                    nums[left], nums[right] = nums[right], nums[left]
                left += 1

            return last_seen
        
        last_red = color_orderer(0, 0)
        if last_red:
            last_white = color_orderer(1, last_red)
        else:
            last_white = color_orderer(1, 0)

        if last_white:
            last_white = color_orderer(2, last_white)
        elif last_red:
            last_white = color_orderer(2, last_red)
        else:
            color_orderer(2, 0)
        


            

        