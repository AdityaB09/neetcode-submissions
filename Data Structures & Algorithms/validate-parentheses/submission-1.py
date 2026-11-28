class Solution:
    def isValid(self, s: str) -> bool:

        toopen = {']':'[','}':'{',')':'('}
        stack=[]

        for i in s:
            if i in toopen:
                if stack and stack[-1]==toopen[i]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(i)
        return (True if stack==[] else False)