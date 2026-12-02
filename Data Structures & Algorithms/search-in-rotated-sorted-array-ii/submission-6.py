class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left, right = 0, len(nums) - 1

        while left < right:
            print(left)
            print(right)
            mid = (right + left) // 2

            if nums[mid] == target or nums[left] == target or nums[right] == target: 
                return True
            if len(nums) < 3:
                if target in nums: return True
                return False


            if nums[mid] > nums[left] and nums[mid] < nums[right]:
                # increasing from left to right
                if target > mid:
                    left = mid + 1
                else:
                    right = mid - 1
            elif nums[mid] > nums[left] and nums[mid] > nums[right]:
                # increasing left to mid, then start of the list after mid and then increasing again
                if target > nums[mid] or (target < nums[mid] and target < nums[left]):
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                # start of the list is between left and mid, it is then increasing until the end
                if nums[mid] == nums[right] and nums[mid] == nums[left]:
                    return self.search(nums[:mid], target) or self.search(nums[mid:], target)
                if target < nums[mid] or (target < nums[mid] and target < nums[right]):
                    right = mid - 1
                else:
                    left = mid + 1

        return False


            