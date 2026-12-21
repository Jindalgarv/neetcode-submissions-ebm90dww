class Solution:
    def isSameTree(self, p, q):
        tree1, tree2 = [], []

        def preorder(root, arr):
            if not root:
                arr.append(None)
                return

            arr.append(root.val)
            preorder(root.left, arr)
            preorder(root.right, arr)

        preorder(p, tree1)
        preorder(q, tree2)

        return tree1 == tree2