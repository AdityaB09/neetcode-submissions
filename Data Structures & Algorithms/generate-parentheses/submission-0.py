class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack,res = [],[]
        def dfs(openN,closedN):
            if openN==closedN==n:
                res.append("".join(stack.copy()))
                return
            
            if openN > closedN:
                stack.append(")")
                dfs(openN,closedN+1)
                stack.pop()
            
            if openN < n:
                stack.append("(")
                dfs(openN+1,closedN)
                stack.pop()
        dfs(0,0)
        return res


        
        