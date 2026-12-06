from collections import defaultdict 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sol = defaultdict(list)

        for w in strs:
            sol[''.join(sorted(w))].append(w)
            
        fin_lis = []
        for v in sol.values():
            fin_lis.append(v)

        return fin_lis