class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []

        def dfs(open_n, close_n):

            if open_n == close_n == n:
                res.append("".join(curr))
                return
            
            if open_n < n:
                curr.append("(")    
                dfs(open_n + 1, close_n)
                curr.pop()
            
            if close_n < open_n:
                curr.append(")")
                dfs(open_n, close_n + 1)
                curr.pop()
        
            return
        
        dfs(0, 0)
        return res
                

        