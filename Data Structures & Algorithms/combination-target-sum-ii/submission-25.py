class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []

        candidates.sort()
        num_cand = len(candidates)

        def dfs(i):
            total = sum(curr)
            
            if total == target:
                res.append(curr.copy())
                return
            if i >= num_cand or total > target:
                return
            
            curr.append(candidates[i])

            dfs(i + 1)
            curr.pop()

            while i + 1 < num_cand and candidates[i] == candidates[i + 1]:
                i += 1
            
            dfs(i + 1)

        dfs(0)
        return res
