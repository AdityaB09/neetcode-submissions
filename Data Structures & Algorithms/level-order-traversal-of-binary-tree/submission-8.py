# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        q = deque([root])
        level = 0
        res = []
        level  = []
        while q:
            res = []
           
            for i in range(len(q)):
                    curr = q.popleft()
                    res.append(curr.val)
                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)
                        #res.append(curr.right.val)
                    
                        #res.append(curr.left.val)
            
            
            level.append(res) 
        return level     