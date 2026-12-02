class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (right + left) // 2

            if nums[mid] == target or nums[left] == target or nums[right] == target: 
                return True

            if nums[mid] > nums[left] and nums[mid] < nums[right]:
                # increasing from left to right
                if target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            elif nums[mid] > nums[left]:
                # increasing left to mid, then start of the list after mid and then increasing again
                if target > nums[mid] or (target < nums[mid] and target < nums[left]):
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                # start of the list is between left and mid, it is then increasing until the end
                if nums[mid] == nums[left]:
                    left += 1
                    continue
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid -1

        return False


            