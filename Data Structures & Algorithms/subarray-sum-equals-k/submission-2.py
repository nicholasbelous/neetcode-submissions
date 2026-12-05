class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counter = defaultdict(int)
        counter[0] = 1

        result = 0
        prefix = 0

        for num in nums:
            prefix += num

            # P_r - P_l = k
    
            # - P_l = k - P_r
            
            # P_l = P_r - k
            result += counter[prefix - k]

            counter[prefix] += 1

        return result