class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.res,self.hei = 0,0
        def dfs(root):
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            
            #self.res = max(self.res,1 + left + right)
            self.hei = max(self.hei,1+max(left,right))
            return 1+max(left,right)
        
        return dfs(root)
        
