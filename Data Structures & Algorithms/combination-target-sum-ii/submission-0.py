from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        
        def backtrack(i, subset, total):
            if total == 0:
                res.append(subset.copy())
                return
            if total < 0 or i >= len(candidates):
                return 
            
            # Include the current candidate
            subset.append(candidates[i])
            backtrack(i + 1, subset, total - candidates[i])
            subset.pop()
            
            # Skip duplicates
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
                
            # Exclude the current candidate and move forward
            backtrack(i + 1, subset, total)
        
        backtrack(0, [], target)
        return res
