from collections import defaultdict 
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference_dict = defaultdict(int)
        sol_arr = []

        for i, n in enumerate(nums):
            if n > target:
                continue

            if n in difference_dict:
                return [difference_dict[n], i]

            difference_dict[target-n] = i
        
        return None
            
            
