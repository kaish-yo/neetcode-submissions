class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []
        open_n, close_n = 0, 0

        def dfs():
            nonlocal open_n, close_n

            if open_n == close_n == n:
                res.append("".join(curr))
                return
            
            if open_n < n:
                curr.append("(")
                open_n += 1
                dfs()
                open_n -= 1
                curr.pop()

            if close_n < open_n:
                curr.append(")")
                close_n += 1
                dfs()
                close_n -= 1
                curr.pop()
        
        dfs()
        return res