class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []

        candidates.sort()

        def dfs(i):
            total = sum(curr)
            if total == target:
                res.append(curr.copy())
                return

            if i >= len(candidates) or total + candidates[i] > target:  # パッチ1
                return

            curr.append(candidates[i])
            dfs(i + 1)
            curr.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:  # パッチ2
                i += 1
            dfs(i + 1)

        dfs(0)
        return res