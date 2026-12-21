class Solution:
    def isSameTree(self, p, q):
        # tree1, tree2 = [], []

        # def preorder(root, arr):
        #     if not root:
        #         arr.append(None)
        #         return

        #     arr.append(root.val)
        #     preorder(root.left, arr)
        #     preorder(root.right, arr)

        # preorder(p, tree1)
        # preorder(q, tree2)

        # return tree1 == tree2
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val!=q.val:
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)