class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        mem = []
        mem.append(cost[0])
        mem.append(cost[1])

        # if len(cost) <= 2:
        #     if len(cost) == 2:
        #         return min(mem)
        #     else:
        #         return 0

        
        for n in range(2, len(cost)):
            mem.append(min((mem[-1]) + cost[n], mem[-2] + cost[n]))

        return min(mem[-1], mem[-2])




