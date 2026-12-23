# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count=0
        self.ans=0
        self.dfs(root,count)
        return self.ans
    def dfs(self,root,count):
        if not root:
            return 
        self.dfs(root.left,count)
        self.count+=1
        if self.count==k:
            self.ans=root.val
            return self.ans
        self.dfs(root.right,count)


        