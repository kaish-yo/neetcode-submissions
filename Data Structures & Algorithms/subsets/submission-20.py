class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, curr = [], []
        nums_len = len(nums)

        def dfs(i):
            if i == nums_len:
                res.append(curr.copy())
                return

            curr.append(nums[i])
            dfs(i + 1)
            curr.pop()
            dfs(i + 1)
        
        dfs(0)
        return res

