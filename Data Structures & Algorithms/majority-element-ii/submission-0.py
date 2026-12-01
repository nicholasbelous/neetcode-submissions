from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        min_elements = len(nums) / 3


        num_counts = Counter(nums)

        sol_arr = []

        for k, v in num_counts.items():
            if v > min_elements:
                sol_arr.append(k)

        return sol_arr